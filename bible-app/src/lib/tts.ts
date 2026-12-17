import { Capacitor } from "@capacitor/core";
import { TextToSpeech, QueueStrategy, type SpeechSynthesisVoice as NativeVoice } from "@capacitor-community/text-to-speech";
import type { LangKey } from "../data/languages";
import { LANGUAGES } from "../data/languages";

type Listener = (speaking: boolean) => void;

// Apple ships a set of sound-effect "novelty" voices (Bahh, Boing, Bubbles,
// Wobble, Zarvox, etc. — see Settings > Accessibility > Spoken Content >
// Voices > English > Novelty) meant for Messages effects, not reading. They
// show up in speechSynthesis.getVoices() indistinguishably from real
// voices, so they're filtered out here rather than left for a reader to
// stumble into while picking a voice for scripture. The native plugin
// reports voices through the same OS catalog, so the same filter applies
// there too.
const NOVELTY_VOICE_NAMES = new Set([
  "albert",
  "bad news",
  "bahh",
  "bells",
  "boing",
  "bubbles",
  "cellos",
  "deranged",
  "good news",
  "hysterical",
  "jester",
  "organ",
  "pipe organ",
  "superstar",
  "trinoids",
  "whisper",
  "wobble",
  "zarvox",
]);

function isNoveltyVoiceName(name: string): boolean {
  return NOVELTY_VOICE_NAMES.has(name.trim().toLowerCase());
}

function isNoveltyVoice(voice: SpeechSynthesisVoice): boolean {
  return isNoveltyVoiceName(voice.name);
}

// Ranks a native voice so the Settings picker can show a handful of good
// ones instead of every installed voice. The plugin's voice list has no
// explicit quality field, but each platform leaks a usable signal anyway:
//
// - iOS: voiceURI is AVSpeechSynthesisVoice's own identifier, which embeds
//   its quality tier as a literal substring — "compact" (the always-on,
//   flat-sounding default), "enhanced", or "premium" (Siri-quality neural
//   voices; both are optional downloads in Settings > Accessibility >
//   Spoken Content > Voices).
// - Android: the plugin doesn't expose a name per voice (Android's own
//   voice.getName() ids like "en-us-x-sfg-local" aren't surfaced; this
//   plugin only reports the locale), so quality can't be read as finely —
//   but `localService` distinguishes the device's offline voices from the
//   network-backed ones, and the network ones are consistently the
//   better-sounding WaveNet-style voices Google ships.
//
// Higher is better; voices this can't place land at the bottom with everything else.
function nativeVoiceTier(voice: { voiceURI: string; localService: boolean }): number {
  if (platform === "ios") {
    const id = voice.voiceURI.toLowerCase();
    if (id.includes("premium")) return 2;
    if (id.includes("enhanced")) return 1;
    return 0;
  }
  return voice.localService ? 0 : 1;
}

// Apple's real named Chinese voices — Tingting & Li-mu (zh-CN, Mandarin),
// Meijia & Yu-shu (zh-TW, Mandarin) — don't register as "enhanced" or
// "premium" in nativeVoiceTier; they're ordinary "compact" voices, the
// same tier as Siri's generic "Siri Voice N" Chinese entries. Generic
// tier-based ranking alone can't tell these two groups apart, and the
// top-5 cap let the Siri ones crowd the named ones out — so for Chinese,
// these four are always kept when installed, regardless of tier, with any
// genuinely Enhanced/Premium Chinese voice (still by the same voiceURI
// heuristic) layered on top of them rather than competing with them for a
// slot. Matched by substring on a hyphen/space-stripped name so "Li-mu",
// "Li mu", "Limu" etc. all count the same way.
const KNOWN_CHINESE_VOICE_NAMES = ["limu", "yushu", "meijia", "tingting"];

function normalizeVoiceName(name: string): string {
  return name.toLowerCase().replace(/[\s-]/g, "");
}

function isKnownChineseVoice(name: string): boolean {
  const normalized = normalizeVoiceName(name);
  return KNOWN_CHINESE_VOICE_NAMES.some((known) => normalized.includes(known));
}

// Collapses same-named duplicates (e.g. a compact and a downloaded Enhanced
// copy of the same voice) down to whichever is the higher tier. Generic so
// it works on both the native plugin's voice objects and the browser's own
// SpeechSynthesisVoice — some browsers (notably iOS Safari) list the exact
// same voice name twice in speechSynthesis.getVoices(), which otherwise
// shows up as a literal duplicate entry in the Settings voice picker.
function dedupeByName<T extends { name: string; voiceURI: string; localService: boolean }>(voices: T[]): T[] {
  const byName = new Map<string, T>();
  for (const v of voices) {
    const key = normalizeVoiceName(v.name);
    const existing = byName.get(key);
    if (!existing || nativeVoiceTier(v) > nativeVoiceTier(existing)) byName.set(key, v);
  }
  return [...byName.values()];
}

// Android's voice "name" is really just its locale (e.g. "English United
// States") repeated for every voice of that language, so several curated
// picks can otherwise show up as indistinguishable duplicates in the
// dropdown — number them in that case so each option is at least pickable.
function labelDuplicates(voices: NativeVoice[]): VoiceInfo[] {
  const nameCounts = new Map<string, number>();
  for (const v of voices) nameCounts.set(v.name, (nameCounts.get(v.name) ?? 0) + 1);
  const seen = new Map<string, number>();
  return voices.map((v) => {
    const total = nameCounts.get(v.name) ?? 1;
    if (total <= 1) return { name: v.name, lang: v.lang, voiceURI: v.voiceURI };
    const n = (seen.get(v.name) ?? 0) + 1;
    seen.set(v.name, n);
    return { name: `${v.name} (${n})`, lang: v.lang, voiceURI: v.voiceURI };
  });
}

// Curates a device's full voice list down to a short, mostly-good-sounding
// set for the Settings picker: filtered to one language, novelty voices
// dropped, then deduped so the OS reporting the same named voice at more
// than one quality tier (e.g. a compact and a downloaded Enhanced
// "Samantha") only keeps its best one. A genuinely Enhanced/Premium voice
// (nativeVoiceTier > 0) is never capped — downloading more of them should
// never make an earlier download disappear from the list — only the plain
// compact ones are capped, and only to fill whatever's left of
// MAX_COMPACT_VOICES once every better voice is already counted; with 5+
// enhanced/premium voices installed, no compact ones show at all, which is
// fine — they were only ever there as a fallback for "nothing better is
// installed". Chinese goes through curateChineseVoices instead — see its
// comment, same no-cap-on-good-voices rule, different starting set.
const MAX_COMPACT_VOICES = 5;

function curateNativeVoices(voices: NativeVoice[], langPrefix: string): VoiceInfo[] {
  const usable = voices.filter((v) => v.lang?.startsWith(langPrefix) && !isNoveltyVoiceName(v.name));
  if (langPrefix === "zh") return curateChineseVoices(usable);
  const deduped = dedupeByName(usable);
  const good = deduped
    .filter((v) => nativeVoiceTier(v) > 0)
    .sort((a, b) => nativeVoiceTier(b) - nativeVoiceTier(a) || a.name.localeCompare(b.name));
  const compact = deduped.filter((v) => nativeVoiceTier(v) === 0).sort((a, b) => a.name.localeCompare(b.name));
  const compactSlots = Math.max(0, MAX_COMPACT_VOICES - good.length);
  return labelDuplicates([...good, ...compact.slice(0, compactSlots)]);
}

function curateChineseVoices(usable: NativeVoice[]): VoiceInfo[] {
  const known = dedupeByName(usable.filter((v) => isKnownChineseVoice(v.name))).sort((a, b) =>
    a.name.localeCompare(b.name),
  );
  const extra = dedupeByName(usable.filter((v) => !isKnownChineseVoice(v.name) && nativeVoiceTier(v) > 0)).sort(
    (a, b) => nativeVoiceTier(b) - nativeVoiceTier(a) || a.name.localeCompare(b.name),
  );
  return labelDuplicates([...known, ...extra]);
}

// Curly/straight double quotation marks — used throughout the WEB
// translation's direct-speech punctuation (0 occurrences in KJV, which
// doesn't quote speech this way at all) — are a known AVSpeechSynthesizer
// compact-voice quirk: reported to read them aloud literally as "quotation
// mark" and, nearby, to mis-segment an ordinary word with an audible pause
// mid-word, as if the quote confused its sentence/prosody parsing. Stripped
// only from the text actually sent to the speech engine, not from what's
// displayed on screen. Deliberately narrow: only the double-quote
// characters (straight included, defensively, though none exist in this
// app's text today) — not single quotes/apostrophes, which this same text
// also uses for ordinary contractions and possessives ("God's", "don't")
// that do need to be read as part of the word.
const SPEECH_UNSAFE_PUNCTUATION = /["\u201c\u201d]/g;

function sanitizeForSpeech(text: string): string {
  return text.replace(SPEECH_UNSAFE_PUNCTUATION, "");
}

// Chrome (most reliably on Android) silently stops speechSynthesis after
// ~15s on a single long utterance — no error, it just goes quiet mid-sentence
// (chromium.org/p/chromium/issues/detail?id=679437, unfixed for years). A
// whole chapter easily runs several minutes as one utterance, so text is
// split into short chunks here and queued as separate utterances instead;
// each finishes well under the cutoff and the next is started from onend.
// Only the web engine needs this — the native plugin talks to the OS's own
// speech engine directly, which doesn't have this WebView-specific bug, so
// the native path speaks one full item (verse) per call with no sub-split.
const MAX_CHUNK_LEN = 180;

function chunkText(text: string): string[] {
  const sentences = text.match(/[^.!?。!?]+[.!?。!?]*/g) ?? [text];
  const chunks: string[] = [];
  let current = "";
  for (const sentence of sentences) {
    const s = sentence.trim();
    if (!s) continue;
    if (current && (current + " " + s).length > MAX_CHUNK_LEN) {
      chunks.push(current);
      current = s;
    } else {
      current = current ? `${current} ${s}` : s;
    }
    // A single sentence longer than the cap on its own still needs splitting
    // (e.g. verses with semicolon-joined clauses and no other punctuation).
    while (current.length > MAX_CHUNK_LEN) {
      chunks.push(current.slice(0, MAX_CHUNK_LEN));
      current = current.slice(MAX_CHUNK_LEN);
    }
  }
  if (current) chunks.push(current);
  return chunks;
}

type EndReason = "natural" | "error" | "stopped";

// A minimal voice shape for the web engine's voice picker (native doesn't
// use this — see listVoices). Kept as its own interface, rather than using
// DOM's SpeechSynthesisVoice directly, so callers like SettingsModal don't
// need to care which engine's voice list they're looking at.
export interface VoiceInfo {
  name: string;
  lang: string;
  voiceURI: string;
}

const isNative = Capacitor.isNativePlatform();
const platform = Capacitor.getPlatform();

class TtsController {
  private synth: SpeechSynthesis | null =
    !isNative && typeof window !== "undefined" && "speechSynthesis" in window ? window.speechSynthesis : null;
  private activeId: string | null = null;
  private listeners = new Map<string, Set<Listener>>();
  private wakeLock: WakeLockSentinel | null = null;
  // Only one utterance queue is ever active at a time (one shared synth
  // channel), so a single slot — not a map — is enough to track who gets
  // told why their speech ended: "natural" (queue ran out on its own, e.g.
  // so a caller can advance to the next chapter) vs. "error" or "stopped"
  // (interrupted — don't advance).
  private activeOnEnd: ((reason: EndReason) => void) | null = null;
  // Read from Settings (see lib/db.ts's speechRate) and kept in sync by
  // App.tsx; applied to each utterance as it's spoken, so a rate change
  // mid-chapter takes effect from the next verse rather than needing
  // playback restarted.
  private rate = 0.95;

  setRate(rate: number) {
    this.rate = rate;
  }

  // Native-only state. The plugin has no pause/resume of its own (iOS's
  // AVSpeechSynthesizer and Android's TextToSpeech both can pause mid-
  // utterance, but this plugin doesn't expose it) — "pause" here means
  // "stop, but remember which item we were on," and "resume" restarts that
  // same item from its beginning rather than mid-word. Not a perfect match
  // for the web engine's real pause/resume, but far better than losing your
  // place in the chapter entirely, and the only option without a deeper
  // native plugin of our own.
  private nativeItems: string[] | null = null;
  private nativeIndex = 0;
  private nativeLangCode = "en-US";
  private nativeVoice: NativeVoice | null = null;
  private nativeOnItemStart: ((itemIndex: number) => void) | undefined;
  private nativePaused = false;
  // Bumped on every stop()/speak() so an in-flight native speak() promise
  // (which can take seconds to resolve, or resolve late after a stop())
  // knows not to advance the queue once it's no longer the current session —
  // the same role this.activeId !== id plays for the web engine's onend.
  private nativeGeneration = 0;

  private nativeVoicesCache: NativeVoice[] | null = null;
  private nativeVoicesPromise: Promise<NativeVoice[]> | null = null;
  private nativeVoicesListeners = new Set<() => void>();

  constructor() {
    if (!isNative && typeof document !== "undefined") {
      // The Wake Lock API auto-releases when the tab is hidden, so a
      // re-lock is needed on return — this is what actually stops "screen
      // went dark, reading stopped": without holding the screen awake, the
      // OS auto-dims/locks after inactivity and the phone suspends page JS,
      // which silently kills mid-chapter speech synthesis. The native
      // engine doesn't need this at all: TTSOptions' iOS "playback" audio
      // category (set in nativeSpeakOne below) keeps audio going through
      // screen lock on its own, the way any other playback app does.
      document.addEventListener("visibilitychange", () => {
        if (document.visibilityState === "visible" && this.activeId && this.synth?.speaking) {
          this.acquireWakeLock();
        }
      });
    }
    if (isNative) {
      // Kicks off in the background; listVoices() returns whatever's cached
      // so far (possibly still empty) and the Settings voice picker is
      // already set up to redraw itself once subscribeVoicesChanged fires,
      // the same "voices arrive late" handling it already had for browsers
      // that load their voice list asynchronously.
      this.loadNativeVoices();
    }
  }

  private async loadNativeVoices(): Promise<NativeVoice[]> {
    if (this.nativeVoicesCache) return this.nativeVoicesCache;
    if (!this.nativeVoicesPromise) {
      this.nativeVoicesPromise = TextToSpeech.getSupportedVoices()
        .then((res) => res.voices)
        .catch(() => []);
    }
    const voices = await this.nativeVoicesPromise;
    this.nativeVoicesCache = voices;
    this.nativeVoicesListeners.forEach((cb) => cb());
    return voices;
  }

  // The OS voice catalog is otherwise only read once, at app startup (see
  // loadNativeVoices) — so a voice downloaded afterward in the phone's own
  // voice settings wouldn't show up here until the app fully relaunches.
  // SettingsModal calls this each time the voice picker is opened so a
  // just-downloaded voice can appear without that. subscribeVoicesChanged
  // listeners (already wired up for the slower "voices arrive late on
  // startup" case) are what actually redraws the picker once this resolves.
  // No-op on web: the browser's own "voiceschanged" event already covers it.
  refreshNativeVoices() {
    if (!isNative) return;
    const promise = TextToSpeech.getSupportedVoices()
      .then((res) => res.voices)
      .catch(() => this.nativeVoicesCache ?? []);
    this.nativeVoicesPromise = promise;
    promise.then((voices) => {
      this.nativeVoicesCache = voices;
      this.nativeVoicesListeners.forEach((cb) => cb());
    });
  }

  private async acquireWakeLock() {
    try {
      if ("wakeLock" in navigator) {
        this.wakeLock = await navigator.wakeLock.request("screen");
      }
    } catch {
      // Not supported, or the OS denied it — Listen still works, it just
      // won't survive the screen auto-dimming.
    }
  }

  private releaseWakeLock() {
    const lock = this.wakeLock;
    this.wakeLock = null;
    lock?.release().catch(() => {});
  }

  get isSupported(): boolean {
    return isNative || this.synth !== null;
  }

  isSpeaking(id: string): boolean {
    if (isNative) return this.activeId === id && !this.nativePaused;
    return this.activeId === id && this.synth !== null && this.synth.speaking;
  }

  subscribe(id: string, cb: Listener): () => void {
    if (!this.listeners.has(id)) this.listeners.set(id, new Set());
    this.listeners.get(id)!.add(cb);
    return () => this.listeners.get(id)?.delete(cb);
  }

  private notify(id: string, speaking: boolean) {
    this.listeners.get(id)?.forEach((cb) => cb(speaking));
  }

  private pickVoice(voices: VoiceInfo[], langCode: string, preferredURI?: string): VoiceInfo | null {
    const usable = voices.filter((v) => !isNoveltyVoiceName(v.name));
    if (preferredURI) {
      const chosen = usable.find((v) => v.voiceURI === preferredURI);
      if (chosen) return chosen;
    }
    const exact = usable.find((v) => v.lang === langCode);
    if (exact) return exact;
    const prefix = langCode.split("-")[0];
    return usable.find((v) => v.lang?.startsWith(prefix)) ?? null;
  }

  // All installed voices matching a language (e.g. "en" or "zh"), for the
  // voice picker in Settings. Voice lists load asynchronously on some
  // browsers, and on native always load asynchronously (see
  // loadNativeVoices) — see subscribeVoicesChanged. Native returns a short,
  // best-effort-ranked list rather than everything installed — see
  // curateNativeVoices.
  listVoices(langPrefix: string): VoiceInfo[] {
    if (isNative) return curateNativeVoices(this.nativeVoicesCache ?? [], langPrefix);
    if (!this.synth) return [];
    const usable = this.synth.getVoices().filter((v) => v.lang?.startsWith(langPrefix) && !isNoveltyVoice(v));
    return dedupeByName(usable);
  }

  subscribeVoicesChanged(cb: () => void): () => void {
    if (isNative) {
      this.nativeVoicesListeners.add(cb);
      return () => this.nativeVoicesListeners.delete(cb);
    }
    if (!this.synth) return () => {};
    this.synth.addEventListener("voiceschanged", cb);
    return () => this.synth?.removeEventListener("voiceschanged", cb);
  }

  // Clears activeId/activeOnEnd *before* calling cancel(), not after — some
  // engines fire the in-flight utterance's onend/onerror synchronously
  // inside cancel(), and speakQueue's `this.activeId !== id` guard only
  // blocks that spurious continuation if activeId has already been nulled
  // out by the time it runs.
  stop() {
    const prev = this.activeId;
    const onEnd = this.activeOnEnd;
    this.activeId = null;
    this.activeOnEnd = null;
    if (isNative) {
      this.nativeGeneration++;
      this.nativeItems = null;
      this.nativePaused = false;
      TextToSpeech.stop().catch(() => {});
    } else {
      if (!this.synth) return;
      this.synth.cancel();
    }
    this.releaseWakeLock();
    if (prev) this.notify(prev, false);
    onEnd?.("stopped");
  }

  toggle(id: string, text: string | string[], lang: LangKey, preferredVoiceURI?: string) {
    if (this.activeId === id && this.isSpeaking(id)) {
      this.stop();
      return;
    }
    this.speak(id, text, lang, preferredVoiceURI);
  }

  // Start-only primitive (stops whatever was playing first, same as
  // toggle, but always starts the new one rather than toggling it off).
  // onEnd fires exactly once per call, with "natural" only when the whole
  // queue finished on its own — the signal a caller like the chapter
  // player uses to decide whether to advance. onItemStart, if given, fires
  // once per *input* array element the moment it starts speaking — on the
  // web engine a single long verse can still split into several chunks
  // internally (see chunkText), but that should never move a verse-by-verse
  // "now reading" highlight mid-verse, only when playback actually crosses
  // into the next one; the native engine never sub-splits an item at all,
  // so there onItemStart always lines up with one full item.
  speak(
    id: string,
    text: string | string[],
    lang: LangKey,
    preferredVoiceURI?: string,
    onEnd?: (reason: EndReason) => void,
    onItemStart?: (itemIndex: number) => void,
  ) {
    if (!this.isSupported) return;
    this.stop();
    const items = (Array.isArray(text) ? text : [text]).map((s) => sanitizeForSpeech(s.trim())).filter(Boolean);
    if (items.length === 0) return;
    const langCode = LANGUAGES.find((l) => l.key === lang)?.speechLang ?? "en-US";
    this.activeId = id;
    this.activeOnEnd = onEnd ?? null;
    this.notify(id, true);

    if (isNative) {
      // Only resolves to a specific voice when the user actually picked
      // one. "Automatic" (no preferredVoiceURI) leaves nativeVoice null,
      // which makes nativeSpeakFrom below pass no voice index at all —
      // that's what lets the OS use its own real default voice for the
      // language, rather than pickVoice's generic "first match" fallback
      // (meant for ranked browser voice lists, not this plugin's
      // unordered-by-quality one).
      this.nativeVoice = preferredVoiceURI
        ? (this.pickVoice(this.nativeVoicesCache ?? [], langCode, preferredVoiceURI) as NativeVoice | null)
        : null;
      this.nativeItems = items;
      this.nativeIndex = 0;
      this.nativeLangCode = langCode;
      this.nativeOnItemStart = onItemStart;
      this.nativePaused = false;
      const generation = ++this.nativeGeneration;
      this.nativeSpeakFrom(id, generation, 0);
      return;
    }

    this.acquireWakeLock();
    const chunks: string[] = [];
    const chunkItemIndex: number[] = [];
    items.forEach((item, itemIndex) => {
      for (const chunk of chunkText(item).filter((s) => s.trim())) {
        chunks.push(chunk);
        chunkItemIndex.push(itemIndex);
      }
    });
    if (chunks.length === 0) {
      this.finish(id, "natural");
      return;
    }
    const voice = this.pickVoice(this.synth!.getVoices(), langCode, preferredVoiceURI);
    this.speakQueue(id, chunks, chunkItemIndex, 0, langCode, voice as SpeechSynthesisVoice | null, onItemStart);
  }

  // Runs items[index..] in order via sequential plugin calls, each awaited
  // before the next starts (the plugin's speak() promise resolves once that
  // utterance finishes). `generation` guards against a stop()+speak() called
  // while an earlier item's promise is still pending — if nativeGeneration
  // has moved on by the time it resolves, this stops silently rather than
  // continuing a queue nothing is listening to anymore.
  private async nativeSpeakFrom(id: string, generation: number, index: number) {
    const items = this.nativeItems;
    if (!items || generation !== this.nativeGeneration) return;
    if (index >= items.length) {
      this.finish(id, "natural");
      return;
    }
    this.nativeIndex = index;
    this.nativeOnItemStart?.(index);
    try {
      await TextToSpeech.speak({
        text: items[index],
        lang: this.nativeLangCode,
        rate: this.rate,
        // this.nativeVoice was matched against this.nativeVoicesCache in
        // speak(), so its index there is what the plugin expects — it
        // takes a position in its own voice list, not a voiceURI.
        voice: this.nativeVoice ? (this.nativeVoicesCache ?? []).indexOf(this.nativeVoice) : undefined,
        category: "playback",
        queueStrategy: QueueStrategy.Flush,
      });
    } catch {
      if (generation === this.nativeGeneration) this.finish(id, "error");
      return;
    }
    if (generation !== this.nativeGeneration) return;
    this.nativeSpeakFrom(id, generation, index + 1);
  }

  pause(id: string) {
    if (this.activeId !== id) return;
    if (isNative) {
      if (this.nativePaused || !this.nativeItems) return;
      this.nativePaused = true;
      this.nativeGeneration++; // stop the in-flight item without ending the session
      TextToSpeech.stop().catch(() => {});
      this.notify(id, false);
      return;
    }
    if (!this.synth || this.synth.paused) return;
    this.synth.pause();
  }

  resume(id: string) {
    if (this.activeId !== id) return;
    if (isNative) {
      if (!this.nativePaused || !this.nativeItems) return;
      this.nativePaused = false;
      this.notify(id, true);
      const generation = ++this.nativeGeneration;
      this.nativeSpeakFrom(id, generation, this.nativeIndex);
      return;
    }
    if (!this.synth || !this.synth.paused) return;
    this.synth.resume();
  }

  isPaused(id: string): boolean {
    if (isNative) return this.activeId === id && this.nativePaused;
    return this.activeId === id && !!this.synth?.paused;
  }

  private finish(id: string, reason: EndReason) {
    const onEnd = this.activeOnEnd;
    this.activeId = null;
    this.activeOnEnd = null;
    this.nativeItems = null;
    this.releaseWakeLock();
    this.notify(id, false);
    onEnd?.(reason);
  }

  private speakQueue(
    id: string,
    chunks: string[],
    chunkItemIndex: number[],
    index: number,
    langCode: string,
    voice: SpeechSynthesisVoice | null,
    onItemStart?: (itemIndex: number) => void,
  ) {
    if (!this.synth || this.activeId !== id) return;
    if (index >= chunks.length) {
      this.finish(id, "natural");
      return;
    }
    // Only fires on the first chunk of a new item, not every chunk within
    // one long verse that had to be split — see speak()'s onItemStart doc.
    if (index === 0 || chunkItemIndex[index] !== chunkItemIndex[index - 1]) {
      onItemStart?.(chunkItemIndex[index]);
    }
    const utter = new SpeechSynthesisUtterance(chunks[index]);
    utter.lang = langCode;
    if (voice) utter.voice = voice;
    utter.rate = this.rate;
    utter.onend = () => this.speakQueue(id, chunks, chunkItemIndex, index + 1, langCode, voice, onItemStart);
    utter.onerror = () => this.finish(id, "error");
    this.synth.speak(utter);
  }
}

export const tts = new TtsController();

export function stripHtml(html: string): string {
  const tmp = document.createElement("div");
  tmp.innerHTML = html;
  return tmp.textContent ?? "";
}
