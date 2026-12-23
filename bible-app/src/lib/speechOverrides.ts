import type { LangKey } from "../data/languages";

// Per-verse text substitutions for read-aloud only, never shown on screen.
// Sixty Chinese polyphone/pronunciation characters disambiguated so far
// -- the first ten flagged by readers directly (為/为 "wéi"/"wèi", 得
// "dé"/toneless "de", 地 "dì"/toneless "de", 長/长 "cháng"/"zhǎng", 覺/觉
// "jué"/"jiào", 差 "chāi"/"chà", 惡/恶 "è"/"wù", 行 "xíng"/"háng", 難/难
// "nán"/"nàn", plus 兒/儿 "ér" sounding clipped when standalone), the other
// forty-nine from six rounds of a broader proactive sweep of common
// Mandarin polyphones checked against this app's own corpus, plus one
// more (僕/仆) found while checking a reader-reported verse directly --
// see scripts/generate-speech-overrides.py's
// own module docstring for the complete list and the reasoning behind each
// one. There's no reliable per-character pronunciation override API on
// either platform's TTS engine (checked for both iOS's AVSpeechSynthesizer
// and Android's TextToSpeech -- SSML <phoneme>/IPA-hint support is
// undocumented or inconsistent across OS versions on both), so
// scripts/generate-speech-overrides.py instead disambiguates each
// occurrence by its actual sentence context (rules validated by hand
// against this corpus -- see that script's own comments) and substitutes
// an unambiguous homophone -- one per character/reading, listed in that
// script's own SUBS dict and documented individually there -- directly
// into a speech-only copy of the text. Only Chinese is affected (0 occurrences in
// KJV/WEB); only verses where at least one substitution actually happened
// have an entry here at all, so this file is a sparse override, not a full
// copy of the Bible -- any verse/book/chapter missing here just means
// "nothing to override," not "data missing," and callers should fall back
// to the verse's own normal display text exactly as read elsewhere.
type SpeechOverrides = Record<string, Record<string, Record<string, string>>>;

const memCache = new Map<LangKey, Promise<SpeechOverrides>>();

function loadSpeechOverrides(lang: LangKey): Promise<SpeechOverrides> {
  let p = memCache.get(lang);
  if (!p) {
    p = fetch(`${import.meta.env.BASE_URL}speech-text/${lang}.json`)
      .then((res) => (res.ok ? (res.json() as Promise<SpeechOverrides>) : {}))
      .catch(() => ({}));
    memCache.set(lang, p);
  }
  return p;
}

// Resolves a whole chapter's worth of verses at once (the chapter player's
// only caller today) -- one override-file fetch per chapter read rather
// than one per verse. Verses with no override just pass their own `t`
// straight through.
export async function resolveChapterSpeechText(
  lang: LangKey,
  bookId: string,
  chapter: number,
  verses: { n: number; t: string }[],
): Promise<string[]> {
  const overrides = await loadSpeechOverrides(lang);
  const chapterOverrides = overrides[bookId]?.[String(chapter)];
  if (!chapterOverrides) return verses.map((v) => v.t);
  return verses.map((v) => chapterOverrides[String(v.n)] ?? v.t);
}
