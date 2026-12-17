#!/usr/bin/env python3
"""Generate public/speech-text/{zh-hant,zh-hans}.json: a sparse, read-aloud-
only override of 為/为 ("wéi", to be/become/act/serve as, vs "wèi", for/
because of/for the sake of) -- one of Chinese's most common polyphonic
(多音字) characters, which a reader found the OS's own Chinese TTS voices
mispronouncing often enough to flag directly.

There is no reliable per-character pronunciation override on either
platform's native TTS engine: AVSpeechSynthesizer's SSML and IPA-hint paths
are documented as flaky and inconsistent across iOS versions, and Android's
TextToSpeech framework has long had partial/engine-dependent SSML support
with no confirmed phoneme-override API at all (researched before building
this -- both platforms' own built-in Chinese voices get this wrong on their
own; there is no "turn on better pronunciation" setting to reach for). The
practical, offline, cross-platform fix real systems actually rely on for
this kind of problem is a curated dictionary rather than live inference --
and since this app's whole corpus (the Bible text) is small and fixed, that
dictionary can be built once, here, at authoring time, rather than needing
any model shipped in the app itself.

Approach: classify every occurrence of 為/为 in the actual verse text by its
immediate (one-character) preceding/following context, then substitute an
unambiguous homophone -- 維/维 for "wéi", 位 for "wèi" -- directly into a
speech-only copy of that one verse's text. The DISPLAYED text (public/bible/
...) is never touched; only public/speech-text/{lang}.json, a sparse
override the app's read-aloud feature consults before handing text to the
TTS engine (see src/lib/speechOverrides.ts) -- a verse/book/chapter missing
from that file just means nothing needed overriding there, not missing data.

The classification rules below were built by directly sampling real
occurrences in THIS corpus (not generic Chinese), then validated with THREE
full rounds of hand-checking 20 random samples from each of the wei2/wei4
buckets (60 checks total), fixing every false positive found each round,
converging to 100% accuracy in the last two rounds. About 80% of all 7,951
occurrences get classified; the remaining ~20% are deliberately left
unclassified (and thus unchanged) rather than guessed at, since a wrong
substitution is worse than the status quo the OS's own voice already gives.
Known, deliberately-accepted gaps (safe misses, not errors): split verb-
object-為-complement constructions where something sits between the
governing verb and 為 (e.g. "稱...為..." with a name in between, or "以...
為..." with an object in between -- only the immediately-adjacent case is
checked); and any predicate-complement noun not in this specific list (e.g.
"為肢體", "為首", "為禮物" are real but uncommon enough not to have been
worth adding another trigger character for, given the risk each added
following-noun character brings of colliding with an unrelated "為+that
noun+verb" beneficiary construction elsewhere -- see WEI2_FOLLOWING's own
comment for three confirmed examples of exactly that).

zh-hant and zh-hans use the identical rule set (same 1:1 simplified
counterparts for every trigger character) because zh-hans is itself a
mechanical, sentence-for-sentence OpenCC conversion of zh-hant (see this
app's own credits) -- confirmed by running both corpora through these rules
and diffing the per-occurrence classification: zero mismatches, after
adding 什 as a following-trigger alongside 甚 (为甚么/為甚麼 and 为什么 are
the same word; this app's zh-hans was separately corrected earlier from the
naive-OpenCC "甚么" to the actual Mainland-standard "什么" -- see that
commit -- so the two scripts no longer share the same following character
in that one very common word, and would otherwise have silently drifted
apart here too).

Usage: python3 scripts/generate-speech-overrides.py
(no arguments -- always processes every book under public/bible/zh-hant and
public/bible/zh-hans, and always writes both output files in full)
"""

import json
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 難(難為 "to trouble/make it hard for" nanwei2) and 足(不足為 "not enough
# to be considered") -- both wei2 regardless of what follows.  人 was tried
# and removed: it only held up for one narrow idiom ("在X人為Y") and
# collided with the much more common and much stronger 為甚麼/為何
# interrogative (e.g. "猶大人為甚麼" was wrongly forced to wei2 by 人
# outranking the following-甚 check below).
STRONG_WEI2_PRECEDING = set("成作變变以看稱称算立定改選选認认做視视拜奉封尊編编取娶訂订升合分譯译信顯显本得別别冒行難难足")

# 為 immediately followed by one of these is a predicate-complement noun
# ("as/to be X") -- checked BEFORE the weaker preceding modals below,
# because a clear predicate noun outranks a soft modal hint (see "必為大日"
# = "shall BE a great day", not "for a great day", even though 必 alone
# usually does mean "for" -- "必為我建立"/"必為你建造" are "for", because 我/
# 你 aren't in this noun set, only 大/業/妻/etc. are). 聖/惡/義/荒/王 are
# deliberately excluded even though "分別為聖"/"看為惡"/"顯為義"/"變為荒"/
# "立他為王" are all genuine wei2, because those are already caught by
# STRONG_WEI2_PRECEDING (別/看/顯/變/立) and each of these five is also the
# first character of, or itself, a noun where 為 means "for" instead when a
# verb follows it rather than ending the clause -- "為聖徒捐錢" (for the
# saints), "為聖事勞碌" (for holy service), "為惡人禱告" (for the wicked),
# "為義人" (for the righteous), "為王讀這文字" (for the king, i.e. read this
# on the king's behalf, not "serves as king") -- all confirmed as real false
# positives in this corpus during validation, not hypothetical.
WEI2_FOLLOWING = set("業业妻祭有妙希證证奴婢難难止")

# "為大衛"/"為大利拉"/"為大马士革" etc: 為 followed by 大 is only wei2 when
# 大 stands alone as the adjective "great" (not the first character of a
# longer proper name) -- special-cased ahead of the general noun check.
PROPER_NOUN_DA = re.compile("[為为]大(衛|卫|利拉|马|馬)")

# Weaker than STRONG_WEI2_PRECEDING/the 因 check above and WEI2_FOLLOWING --
# see the comment on WEI2_FOLLOWING for why 必 specifically needs to lose to
# a following predicate noun. No false positive found for 是/又/我 in
# validation, but kept in this weaker tier rather than promoted, since all
# of them are common enough subject/modal words to risk the same kind of
# noun collision 必 had if a predicate-noun case turns up later.
WEAK_WEI4_PRECEDING = set("是必又我")

# 他/我/你/祂/它/她/神/耶/那/這/自/罪 as a direct beneficiary pronoun/noun
# ("for X"); 何/甚/什/此/了/要/著 as part of a fixed wei4 compound (為何/為
# 甚麼/為什麼/為此/為了/為要/為著). 甚 and 什 both included: see this
# script's own docstring for why "為甚麼"(zh-hant)/"為什麼"(zh-hans) must
# both resolve the same way.
WEI4_FOLLOWING = set("他我你祂它她神耶那這这自何甚什此了要著着罪")


def classify(text, i):
    """i is the index of the 為/为 character. Returns 'wei2', 'wei4', or None
    (None means: leave this occurrence exactly as it is, unclassified)."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if PROPER_NOUN_DA.match(text[i : i + 4]):
        return "wei4"
    if before == "因":
        return "wei4"
    if before in STRONG_WEI2_PRECEDING:
        return "wei2"
    if after1 == "大" or after1 in WEI2_FOLLOWING:
        return "wei2"
    if before in WEAK_WEI4_PRECEDING:
        return "wei4"
    if after1 in WEI4_FOLLOWING:
        return "wei4"
    return None


SUBS = {
    "zh-hant": {"wei2": "維", "wei4": "位"},
    "zh-hans": {"wei2": "维", "wei4": "位"},
}
CHAR = {"zh-hant": "為", "zh-hans": "为"}


# The ~15 largest books are split into 2-3 part files each (gen-1.json/
# gen-2.json/gen-3.json instead of one gen.json -- see src/lib/bookSplits.ts
# and scripts/build-search-index.mjs's own version of this same
# concatenation). Each part file's own "chapters" array restarts at index 0,
# NOT at that part's real starting chapter -- gen-2.json's index 0 is real
# Genesis chapter 18, gen-3.json's index 0 is real chapter 35. An earlier
# version of this script used each file's own ci+1 as the chapter number
# directly, which silently collided: gen-3.json's real chapters 35-41
# (mislabeled 1-7 by that bug) overwrote gen-1.json's real chapters 1-7's
# entries outright, since both got filed under the same low chapter-number
# keys in the same book's dict -- confirmed from a reader's own report of
# wrong audio between Genesis 1:6 and 1:7 (real chapter 1, verse 7 has no
# 為/为 at all and should have had no override; what actually played there
# was really Genesis 35:7's wèi-classified "因為" instead, from gen-3.json
# bleeding into the "7" key gen-1.json had never written an entry for).
PART_FILE = re.compile(r"^(.+)-(\d+)$")


def load_book_chapters(lang):
    """Returns {bookId: [chapters...]}, each book's chapters concatenated in
    part order regardless of how many files it's split across on disk."""
    parts = {}  # bookId -> {partNumber: chapters[]}
    singles = {}  # bookId -> chapters[]
    for path in sorted(glob.glob(os.path.join(ROOT, "public", "bible", lang, "*.json"))):
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        stem = os.path.basename(path)[: -len(".json")]
        m = PART_FILE.match(stem)
        if m:
            book_id, part_number = m.group(1), int(m.group(2))
            parts.setdefault(book_id, {})[part_number] = d["chapters"]
        else:
            singles[d["id"]] = d["chapters"]
    books = dict(singles)
    for book_id, part_map in parts.items():
        books[book_id] = [chapter for n in sorted(part_map) for chapter in part_map[n]]
    return books


def process(lang):
    char = CHAR[lang]
    subs = SUBS[lang]
    overrides = {}
    stats = {"wei2": 0, "wei4": 0, "verses_changed": 0}
    for book, chapters in load_book_chapters(lang).items():
        for ci, chapter in enumerate(chapters):
            for v in chapter:
                t = v["t"]
                if char not in t:
                    continue
                new_chars = list(t)
                changed = False
                for m in re.finditer(char, t):
                    i = m.start()
                    cls = classify(t, i)
                    if cls:
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
                        changed = True
                if changed:
                    new_text = "".join(new_chars)
                    overrides.setdefault(book, {}).setdefault(str(ci + 1), {})[str(v["n"])] = new_text
                    stats["verses_changed"] += 1
    return overrides, stats


def main():
    out_dir = os.path.join(ROOT, "public", "speech-text")
    os.makedirs(out_dir, exist_ok=True)
    for lang in ("zh-hant", "zh-hans"):
        overrides, stats = process(lang)
        out_path = os.path.join(out_dir, f"{lang}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(overrides, f, ensure_ascii=False, separators=(",", ":"))
        size = os.path.getsize(out_path)
        print(lang, stats, f"-> {out_path} ({size} bytes)")


if __name__ == "__main__":
    main()
