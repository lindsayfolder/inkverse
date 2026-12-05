// Strong's word-study data (prototype scope: KJV only, one chapter so far --
// John 1 -- so a reader can "feel" the real feature before a full-Bible
// build is committed to). Mirrors lib/crossrefs.ts's loading pattern: fetch
// once, memoize, resolve to {} on any failure (including a plain 404 for
// every chapter that doesn't have a tag file yet).
//
// The lexicon is a single shared dictionary (like crossrefs, not per-
// translation -- there's only one KJV). Each chapter's tag file stores only
// a {wordIndex, lexiconKey} pair per tagged occurrence, not the repeated
// Greek string, so repeating the same root many times in one chapter costs
// almost nothing -- see the word-index convention below.
//
// wordIndex counts only "word" tokens (matching /[A-Za-z']+/) within the
// verse's plain text, left to right, 0-based -- punctuation and whitespace
// don't get their own index. Rendering must tokenize with the exact same
// rule (see renderStrongsVerse in App.tsx) or indices will point at the
// wrong word.

export interface StrongsEntry {
  g: string; // the Greek/Hebrew word itself
  n: string; // Strong's number, e.g. "G3056"
  t: string; // transliteration + rough pronunciation
  gl: string; // short gloss; may contain simple <b> tags
}

export interface StrongsTag {
  w: number; // word index within the verse (content-word tokens only)
  k: string; // key into the shared lexicon
}

let lexiconPromise: Promise<Record<string, StrongsEntry>> | null = null;
export function loadStrongsLexicon(): Promise<Record<string, StrongsEntry>> {
  if (!lexiconPromise) {
    lexiconPromise = fetch(`${import.meta.env.BASE_URL}strongs/lexicon.json`)
      .then((res) => (res.ok ? (res.json() as Promise<Record<string, StrongsEntry>>) : {}))
      .catch(() => ({}));
  }
  return lexiconPromise;
}

const chapterCache = new Map<string, Promise<Record<string, StrongsTag[]>>>();
export function loadChapterStrongsTags(bookId: string, chapter: number): Promise<Record<string, StrongsTag[]>> {
  const key = `${bookId}-${chapter}`;
  let p = chapterCache.get(key);
  if (!p) {
    p = fetch(`${import.meta.env.BASE_URL}strongs/kjv/${key}.json`)
      .then((res) => (res.ok ? (res.json() as Promise<Record<string, StrongsTag[]>>) : {}))
      .catch(() => ({}));
    chapterCache.set(key, p);
  }
  return p;
}
