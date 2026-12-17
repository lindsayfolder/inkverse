import type { LangKey } from "../data/languages";

// Per-verse text substitutions for read-aloud only, never shown on screen.
// Currently just one thing: 為/为 ("wéi", to be/become/act as, vs "wèi",
// for/because of) is one of Chinese's most common polyphonic characters, and
// the OS's own Chinese TTS voices get it wrong often enough that a reader
// specifically flagged it. There's no reliable per-character pronunciation
// override API on either platform's TTS engine (checked for both iOS's
// AVSpeechSynthesizer and Android's TextToSpeech -- SSML <phoneme>/IPA-hint
// support is undocumented or inconsistent across OS versions on both), so
// scripts/generate-speech-overrides.py instead disambiguates each
// occurrence by its actual sentence context (rules validated by hand against
// this corpus -- see that script's own comments) and substitutes an
// unambiguous homophone -- 維/维 for "wéi", 位 for "wèi" -- directly into a
// speech-only copy of the text. Only Chinese is affected (0 occurrences in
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
