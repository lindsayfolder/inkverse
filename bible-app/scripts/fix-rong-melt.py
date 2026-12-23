#!/usr/bin/env python3
"""Replace 鎔/镕 with the modern standard 熔 everywhere it means "to melt"
in this app's content (镕化/鎔化 "to melt/dissolve", the only word 鎔/镕
ever forms in this corpus -- confirmed by direct inspection of all 11
occurrences, all in public/bible/zh-hant and public/bible/zh-hans, zero
elsewhere in public/insights, public/explain, public/characters, or
public/bookintro).

鎔/镕 (róng) and 熔 (róng) are both read identically -- this is a
displayed-TEXT correction, not a pronunciation fix like the ones in
scripts/generate-speech-overrides.py. 熔 is the modern standard character
for "to melt/fuse" (熔化, 熔點/熔点, 熔岩 "lava", 熔爐/熔炉 "furnace") in
both Traditional and Simplified orthography; 鎔/镕 is a much rarer,
more literary/archaic variant today used mainly in proper nouns (e.g.
朱鎔基/朱镕基, Zhu Rongji) -- not the word this app's own 1919 Union
Version text uses it for. A reader flagged 詩篇22:14/诗篇22:14 ("我心在我
裡面如蠟鎔化"/"我心在我里面如蜡镕化", "my heart... is melted") as using
a nonstandard character specifically in the Simplified edition, and asked
for other instances of the same mistake to be checked -- the Traditional
edition's own 鎔 is the same underlying character choice (OpenCC converts
it straight across, not a conversion-drift bug like 甚么/什么), but was
left alone here since the reader scoped the request to Simplified only;
run this again with the zh-hant glob too if that's also wanted.

Each substitution is a straight substring swap (no length change), every
hit was spot-checked by hand to be in the "melt" sense before this script
was written (none are a proper noun), and every file is round-tripped
through json.loads before and after to catch any corruption.

Usage: python3 scripts/fix-rong-melt.py <glob> [<glob> ...]
  e.g. python3 scripts/fix-rong-melt.py "public/bible/zh-hans/*.json"

After running, regenerate the search index and speech-text overrides (both
are built from the scripture files, so they'd otherwise still carry the
old character):
  node scripts/build-search-index.mjs
  python3 scripts/generate-speech-overrides.py
"""
import glob
import json
import sys

PAIRS = [
    ("镕", "熔"),
    ("鎔", "熔"),
]


def main():
    patterns = sys.argv[1:]
    if not patterns:
        print(__doc__)
        sys.exit(1)

    files = []
    for pattern in patterns:
        files.extend(glob.glob(pattern))

    totals = {old: 0 for old, _ in PAIRS}
    for path in sorted(set(files)):
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read()
        new_raw = raw
        per_file = []
        for old, new in PAIRS:
            count = new_raw.count(old)
            if count:
                new_raw = new_raw.replace(old, new)
                totals[old] += count
                per_file.append(f"{old}->{new}:{count}")
        if new_raw == raw:
            continue
        json.loads(raw)
        json.loads(new_raw)
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_raw)
        print(f"{path}: {', '.join(per_file)}")

    print()
    for old, new in PAIRS:
        print(f"{old} -> 熔: {totals[old]} replaced")


if __name__ == "__main__":
    main()
