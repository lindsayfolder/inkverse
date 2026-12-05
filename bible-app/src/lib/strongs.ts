// Strong's word-study data: KJV only (lang "en") -- there's no good public-
// domain word-level Strong's tagging for WEB or the two Chinese
// translations, so this feature is silently inert outside KJV.
//
// The lexicon is a single shared dictionary (like crossrefs, not per-
// translation -- there's only one KJV). Each book's tag file is structured
// like crossrefs' own per-book files -- {chapter: {verse: [...]}} -- and
// stores only a {wordIndex, lexiconKey} pair per tagged occurrence, not the
// repeated Greek/Hebrew string, so a root repeating many times in one
// chapter costs almost nothing.
//
// wordIndex counts only "word" tokens (matching /[A-Za-z']+/) within the
// verse's plain text, left to right, 0-based -- punctuation and whitespace
// don't get their own index. Rendering must tokenize with the exact same
// rule (see renderStrongsVerse in App.tsx) or indices will point at the
// wrong word.
//
// Sourced from the CrossWire KJV module (KJV2003 Project, General Public
// License for distribution for any purpose) and STEPBible's TBESG/TBESH
// brief lexicons (CC BY 4.0, Tyndale House Cambridge) -- see CreditsModal.

export interface StrongsEntry {
  g: string; // the Greek/Hebrew word itself
  n: string; // Strong's number, e.g. "G3056"
  t: string; // transliteration (+ rough pronunciation for the hand-curated entries)
  gl: string; // short gloss; may contain simple <b> tags
}

export interface StrongsTag {
  w: number; // word index within the verse (content-word tokens only)
  k: string; // key into the shared lexicon
}

type StrongsBookFile = Record<string, Record<string, StrongsTag[]>>;

let lexiconPromise: Promise<Record<string, StrongsEntry>> | null = null;
export function loadStrongsLexicon(): Promise<Record<string, StrongsEntry>> {
  if (!lexiconPromise) {
    lexiconPromise = fetch(`${import.meta.env.BASE_URL}strongs/lexicon.json`)
      .then((res) => (res.ok ? (res.json() as Promise<Record<string, StrongsEntry>>) : {}))
      .catch(() => ({}));
  }
  return lexiconPromise;
}

const bookCache = new Map<string, Promise<StrongsBookFile>>();
function loadStrongsBookFile(bookId: string): Promise<StrongsBookFile> {
  let p = bookCache.get(bookId);
  if (!p) {
    p = fetch(`${import.meta.env.BASE_URL}strongs/kjv/${bookId}.json`).then((res) => {
      if (!res.ok) throw new Error(`Failed to load strongs-${bookId}: ${res.status}`);
      return res.json() as Promise<StrongsBookFile>;
    });
    bookCache.set(bookId, p);
    p.catch(() => bookCache.delete(bookId));
  }
  return p;
}

// Not every book has Strong's tags for every chapter/verse -- both quietly
// resolve to an empty map rather than breaking the chapter view.
export async function loadChapterStrongsTags(bookId: string, chapter: number): Promise<Record<string, StrongsTag[]>> {
  try {
    const book = await loadStrongsBookFile(bookId);
    return book[String(chapter)] ?? {};
  } catch {
    return {};
  }
}
