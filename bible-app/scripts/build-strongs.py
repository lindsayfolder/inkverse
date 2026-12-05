#!/usr/bin/env python3
"""Builds public/strongs/lexicon.json and public/strongs/kjv/<book>.json from
two public-domain/CC-BY sources -- neither committed to this repo, since
they're raw source data, not app assets:

1. The CrossWire KJV module's OSIS source (kjv.osis.xml), which embeds a
   Strong's number on (almost) every English word. CrossWire Bible Society
   grants a general public license to use this text for any purpose (see
   kjv.conf's About= field in the repo below). Get it from:
     https://gitlab.com/crosswire-bible-society/kjv
   (kjv.osis.xml in that repo -- NOT kjva.osis.xml, which also includes the
   Apocrypha; this app only needs the 66-book Protestant canon.)

2. STEPBible's brief lexicons (CC BY 4.0, Tyndale House Cambridge), used to
   fill in a {word, transliteration, gloss} entry for every Strong's number
   the KJV tagging actually uses. Get them from:
     https://github.com/STEPBible/STEPBible-Data
   specifically:
     Lexicons/TBESG - Translators Brief lexicon of Extended Strongs for Greek - STEPBible.org CC BY.txt
     Lexicons/TBESH - Translators Brief lexicon of Extended Strongs for Hebrew - STEPBible.org CC BY.txt

Pass the kjv.osis.xml path as argv[1] (default: /tmp/cw-kjv/kjv.osis.xml) and
the STEPBible-Data checkout root as argv[2] (default: /tmp/stepbible-src/STEPBible-Data).

What this does, in order:

1. Parses kjv.osis.xml with lxml (a regex-based first pass mis-handled <w>
   tags that wrap nested inline markup, like <divineName>LORD</divineName>
   appearing *inside* a <w> tag's text, and self-closing <w .../> tags for
   untranslated words with no English rendering at all -- a real XML parser
   sidesteps both). For each verse, each <w> tag becomes one candidate: its
   English text, tokenized into word-chunks, and (for the LAST chunk only --
   see "Content-word policy" below) a Strong's number if that chunk is a
   content word.

   A <w> tag's lemma can list more than one Strong's number (e.g. Hebrew
   "created" = H0853 [untranslatable direct-object marker] + H01254 [the
   actual verb]; Greek "the Word" = G3588 [article] + G3056 [logos]). Taking
   only the LAST one and only applying it to the LAST English word-chunk in
   that tag consistently picks the head content word and drops the
   article/particle, in every case this was checked against -- Greek
   article+noun and Hebrew object-marker+verb orderings are consistent
   enough that this is a real structural pattern, not a guess.

2. Content-word policy:
   - Greek (NT): a tag counts as content only if its *last* Strong's number's
     Robinson morphology code starts with N (noun), V (verb), A (adjective),
     or is exactly ADV (adverb), or is ARAM/HEB (an indeclinable Aramaic or
     Hebrew loanword kept in the Greek text, e.g. "Hosanna", "Talitha cumi"
     -- these are exactly the kind of foreign-word curiosity a reader would
     want explained, so they're included rather than treated as function
     words). Articles (T), pronouns (P/D/R/K/I/X/S/F), conjunctions (CONJ),
     prepositions (PREP), particles (PRT/COND/INJ) are excluded.
   - Hebrew (OT): the file doesn't carry comprehensive part-of-speech data
     the way Robinson's Greek scheme does (most nouns/adjectives have no
     morph attribute at all), so content-word status is "not in
     HEBREW_STOPLIST" -- a short, hand-checked list of the ~25 highest-
     frequency closed-class words (the untranslatable object marker,
     prepositions, conjunctions, personal/demonstrative/relative/
     interrogative pronouns, the negative particle). Everything else
     defaults to content. This intentionally errs toward tagging a few too
     many minor particles rather than ever silently excluding a real content
     word.

3. Alignment: for each verse, this app's own bundled KJV text
   (public/bible/en/<book>.json, or the right part file for the ~15 split
   books -- see bookSplits.ts) is tokenized with the exact same word regex
   lib/strongs.ts's renderer uses, and compared against the OSIS module's
   own word sequence for that verse using difflib.SequenceMatcher. The two
   copies of the KJV aren't always byte-identical (a different edition's
   italics/spelling choice here and there), and a naive position-by-position
   zip would cascade-fail an entire verse after the first local difference;
   SequenceMatcher finds the actual matching runs on either side of a gap,
   so alignment resyncs afterwards. A tag is only ever emitted for a word
   position that matched exactly (case-insensitively) between the two
   texts -- never guessed past a mismatch.

4. Lexicon: public/strongs/lexicon.json's existing hand-curated entries
   (keyed by short mnemonic slugs like "logos", with richer prose glosses)
   are kept exactly as they are and take priority; every other Strong's
   number actually used after alignment gets a plainer, auto-generated
   entry from STEPBible's brief lexicons, keyed by the bare Strong's number
   itself (e.g. "G3056" alongside "logos" for the same G3056 -- tags from
   alignment are re-keyed to prefer the hand-curated slug where one exists).
   A Strong's number alignment uses but that has no brief-lexicon entry is
   dropped rather than shipped with a blank gloss.
"""
import html
import json
import os
import re
import sys
import difflib
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
OSIS_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/cw-kjv/kjv.osis.xml")
STEPBIBLE_ROOT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/tmp/stepbible-src/STEPBible-Data")
TBESG_PATH = STEPBIBLE_ROOT / "Lexicons" / "TBESG - Translators Brief lexicon of Extended Strongs for Greek - STEPBible.org CC BY.txt"
TBESH_PATH = STEPBIBLE_ROOT / "Lexicons" / "TBESH - Translators Brief lexicon of Extended Strongs for Hebrew - STEPBible.org CC BY.txt"

APP_BIBLE_DIR = REPO_ROOT / "public" / "bible" / "en"
OUT_DIR = REPO_ROOT / "public" / "strongs" / "kjv"
LEXICON_PATH = REPO_ROOT / "public" / "strongs" / "lexicon.json"

NS = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"
WORD_RE = re.compile(r"[A-Za-z']+")

# Mirrors src/lib/bookSplits.ts -- which of the ~15 largest books are split
# into N roughly-equal part files (gen-1.json, gen-2.json, gen-3.json, ...).
SPLIT_BOOKS = {
    "psa": 3, "jer": 3, "eze": 3, "gen": 3, "isa": 3,
    "num": 2, "exo": 2, "deu": 2, "luk": 2, "2ch": 2, "act": 2, "mat": 2, "lev": 2, "1sa": 2, "1ki": 2,
}

# This app's 66 book ids (src/data/books.ts) and the OSIS file's own book ids,
# both already in identical canonical Protestant-Bible order -- a plain zip,
# not a lookup table, is enough (verified against books.ts and the file).
APP_BOOK_IDS = [
    "gen","exo","lev","num","deu","jos","jdg","rut","1sa","2sa","1ki","2ki","1ch","2ch","ezr","neh",
    "est","job","psa","pro","ecc","sos","isa","jer","lam","eze","dan","hos","joe","amo","oba","jon",
    "mic","nah","hab","zep","hag","zec","mal","mat","mar","luk","joh","act","rom","1co","2co","gal",
    "eph","phi","col","1th","2th","1ti","2ti","tit","phm","heb","jas","1pe","2pe","1jo","2jo","3jo","jud","rev",
]
OSIS_BOOK_IDS = [
    "Gen","Exod","Lev","Num","Deut","Josh","Judg","Ruth","1Sam","2Sam","1Kgs","2Kgs","1Chr","2Chr",
    "Ezra","Neh","Esth","Job","Ps","Prov","Eccl","Song","Isa","Jer","Lam","Ezek","Dan","Hos","Joel",
    "Amos","Obad","Jonah","Mic","Nah","Hab","Zeph","Hag","Zech","Mal","Matt","Mark","Luke","John",
    "Acts","Rom","1Cor","2Cor","Gal","Eph","Phil","Col","1Thess","2Thess","1Tim","2Tim","Titus",
    "Phlm","Heb","Jas","1Pet","2Pet","1John","2John","3John","Jude","Rev",
]
assert len(APP_BOOK_IDS) == 66 and len(OSIS_BOOK_IDS) == 66
OT_OSIS_BOOKS = set(OSIS_BOOK_IDS[:39])
APP_TO_OSIS = dict(zip(APP_BOOK_IDS, OSIS_BOOK_IDS))

GREEK_CONTENT_PREFIXES = {"N", "V", "A", "ADV", "ARAM", "HEB"}
HEBREW_STOPLIST = {
    "H853", "H413", "H5921", "H4480", "H5973", "H996", "H5704", "H3588", "H3808", "H1571", "H518", "H176",
    "H834", "H4310", "H4100", "H589", "H595", "H859", "H1931", "H1932", "H1992", "H2063", "H2088", "H428", "H587",
}


def norm_strong(raw: str) -> str:
    """'H07225' -> 'H7225', 'G1722' -> 'G1722' -- strip leading zeros to match
    this app's own display convention."""
    letter = raw[0]
    digits = re.sub(r"\D", "", raw[1:])
    return f"{letter}{int(digits)}"


def is_content_hebrew(strong: str) -> bool:
    return strong not in HEBREW_STOPLIST


def is_content_greek(morph_codes: list) -> bool:
    if not morph_codes:
        return False
    return morph_codes[-1].split("-")[0] in GREEK_CONTENT_PREFIXES


def parse_osis(path: Path):
    """Returns {osisBook: {chapter(int): {verse(int): [(word_chunks, key_or_None), ...]}}}."""
    from lxml import etree

    osis_verses = {}
    current = None
    entries = []

    context = etree.iterparse(str(path), events=("end",), tag=(f"{NS}verse", f"{NS}w"))
    for _event, elem in context:
        tag = elem.tag
        if tag == f"{NS}verse":
            sid, eid = elem.get("sID"), elem.get("eID")
            if sid:
                book, chap, verse = sid.split(".")
                current = (book, int(chap), int(verse))
                entries = []
            elif eid and current:
                book, chap, verse = current
                osis_verses.setdefault(book, {}).setdefault(chap, {})[verse] = entries
                current = None
                entries = []
        elif tag == f"{NS}w":
            text = "".join(elem.itertext())
            chunks = WORD_RE.findall(text)
            if current is not None and chunks:
                lemma = elem.get("lemma", "")
                strongs = [norm_strong(t.split(":", 1)[1]) for t in lemma.split() if t.startswith("strong:")]
                key = None
                if strongs:
                    last = strongs[-1]
                    book = current[0]
                    if book in OT_OSIS_BOOKS:
                        key = last if is_content_hebrew(last) else None
                    else:
                        morph = elem.get("morph", "")
                        codes = [t.split(":", 1)[1] for t in morph.split() if t.startswith("robinson:")]
                        key = last if is_content_greek(codes) else None
                entries.append((chunks, key))
            elif current is not None:
                entries.append((chunks, None))
        elem.clear()
        parent = elem.getparent()
        if parent is not None:
            while elem.getprevious() is not None:
                del parent[0]
    return osis_verses


def get_app_book_chapters(book_id: str):
    """Returns {chapter_num(int): {verse_num(int): text}} for the whole book,
    transparently handling the ~15 split-into-parts books."""
    result = {}
    parts = SPLIT_BOOKS.get(book_id)
    if not parts:
        with open(APP_BIBLE_DIR / f"{book_id}.json", encoding="utf-8") as f:
            d = json.load(f)
        for i, verses in enumerate(d["chapters"]):
            result[i + 1] = {v["n"]: v["t"] for v in verses}
    else:
        chap_num = 1
        for p in range(1, parts + 1):
            with open(APP_BIBLE_DIR / f"{book_id}-{p}.json", encoding="utf-8") as f:
                d = json.load(f)
            for verses in d["chapters"]:
                result[chap_num] = {v["n"]: v["t"] for v in verses}
                chap_num += 1
    return result


def load_brief_lexicon(path: Path):
    """TBESG/TBESH are tab-separated: col0=eStrong#, col3=word, col4=translit,
    col6=short gloss. A base Strong's number can have several disambiguated
    sub-entries (e.g. H7225G/H7225H for different senses of the same word);
    the first one wins, which is enough for a short gloss."""
    out = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line or line[0] not in "HG":
                continue
            cols = line.rstrip("\n").split("\t")
            if len(cols) < 7:
                continue
            m = re.match(r"^([HG])0*(\d+)$", cols[0].strip())
            if not m:
                continue
            num = f"{m.group(1)}{int(m.group(2))}"
            if num in out:
                continue
            word, translit, gloss = cols[3].strip(), cols[4].strip().replace(".", ""), cols[6].strip()
            if not word or not gloss:
                continue
            out[num] = {"g": word, "n": num, "t": translit, "gl": html.escape(gloss, quote=False)}
    return out


def main():
    print(f"Parsing {OSIS_PATH} ...", file=sys.stderr)
    osis_verses = parse_osis(OSIS_PATH)

    output_tags = {}
    stats = Counter()
    used_keys = set()

    for app_book_id in APP_BOOK_IDS:
        osis_chapters = osis_verses.get(APP_TO_OSIS[app_book_id], {})
        book_out = {}
        for chap_num, verse_texts in get_app_book_chapters(app_book_id).items():
            osis_chap = osis_chapters.get(chap_num, {})
            chap_out = {}
            for verse_num, app_text in verse_texts.items():
                stats["verses_total"] += 1
                app_words = WORD_RE.findall(app_text)
                osis_entries = osis_chap.get(verse_num)
                if not osis_entries:
                    continue
                osis_words, osis_keys = [], []
                for chunks, key in osis_entries:
                    for i, chunk in enumerate(chunks):
                        osis_words.append(chunk)
                        osis_keys.append(key if i == len(chunks) - 1 else None)
                sm = difflib.SequenceMatcher(
                    None, [w.lower() for w in app_words], [w.lower() for w in osis_words], autojunk=False
                )
                tags = []
                for i, j, size in sm.get_matching_blocks():
                    for k in range(size):
                        key = osis_keys[j + k]
                        if key is None:
                            continue
                        assert app_words[i + k].lower() == osis_words[j + k].lower()
                        tags.append({"w": i + k, "k": key})
                if tags:
                    tags.sort(key=lambda t: t["w"])
                    chap_out[str(verse_num)] = tags
                    stats["verses_tagged"] += 1
                    stats["tags_total"] += len(tags)
                    used_keys.update(t["k"] for t in tags)
            if chap_out:
                book_out[str(chap_num)] = chap_out
        output_tags[app_book_id] = book_out

    print(f"Alignment: {stats['verses_tagged']}/{stats['verses_total']} verses tagged, "
          f"{stats['tags_total']} total tagged occurrences, {len(used_keys)} unique Strong's numbers used",
          file=sys.stderr)

    with open(LEXICON_PATH, encoding="utf-8") as f:
        existing_lexicon = json.load(f)
    existing_by_num = {v["n"]: k for k, v in existing_lexicon.items()}

    brief_greek = load_brief_lexicon(TBESG_PATH)
    brief_hebrew = load_brief_lexicon(TBESH_PATH)

    final_lexicon = dict(existing_lexicon)
    dropped = set()
    for num in sorted(used_keys):
        if num in existing_by_num:
            continue
        entry = (brief_greek if num.startswith("G") else brief_hebrew).get(num)
        if entry:
            final_lexicon[num] = entry
        else:
            dropped.add(num)
    print(f"Lexicon: {len(final_lexicon)} entries ({len(existing_lexicon)} hand-curated kept as-is), "
          f"{len(dropped)} Strong's numbers dropped for lack of a brief-lexicon match", file=sys.stderr)

    for book_out in output_tags.values():
        for chap_out in book_out.values():
            for verse_num, tags in list(chap_out.items()):
                new_tags = []
                for t in tags:
                    if t["k"] in existing_by_num:
                        new_tags.append({"w": t["w"], "k": existing_by_num[t["k"]]})
                    elif t["k"] in final_lexicon:
                        new_tags.append(t)
                if new_tags:
                    chap_out[verse_num] = new_tags
                else:
                    del chap_out[verse_num]

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    total_written = 0
    for book_id, book_out in output_tags.items():
        book_out = {c: v for c, v in book_out.items() if v}
        with open(OUT_DIR / f"{book_id}.json", "w", encoding="utf-8") as f:
            json.dump(book_out, f, ensure_ascii=False, separators=(",", ":"))
        total_written += sum(len(v) for c in book_out.values() for v in c.values())

    with open(LEXICON_PATH, "w", encoding="utf-8") as f:
        json.dump(final_lexicon, f, ensure_ascii=False, separators=(",", ":"))

    print(f"Wrote {len(output_tags)} book files ({total_written} tagged occurrences total) "
          f"and lexicon.json ({len(final_lexicon)} entries)", file=sys.stderr)


if __name__ == "__main__":
    main()
