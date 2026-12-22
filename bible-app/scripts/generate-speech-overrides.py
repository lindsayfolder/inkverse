#!/usr/bin/env python3
"""Generate public/speech-text/{zh-hant,zh-hans}.json: a sparse, read-aloud-
only override for Chinese polyphonic (多音字) characters that a reader found
the OS's own Chinese TTS voices mispronouncing often enough to flag directly.
Nine characters so far: 為/为 ("wéi", to be/become/act/serve as, vs "wèi",
for/because of/for the sake of), 得 ("dé", to obtain/get/be able, vs the
toneless "de" structural particle), 地 ("dì", earth/ground/land, vs the
toneless "de" adverbial particle), 長/长 ("cháng", long/length/lasting, vs
"zhǎng", chief/elder/to grow), 覺/觉 ("jué", to feel/perceive, vs "jiào",
sleep), 差 ("chāi", to send/dispatch, vs "chà", wrong/off/an error), 惡/恶
("è", evil/wicked, vs "wù", to hate/detest), and 行 ("xíng", to walk/go/
do/act, vs "háng", a row/line or a trade/rank).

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

Approach: classify every occurrence of each of these nine characters in the
actual verse text by its immediate surrounding context, then substitute an
unambiguous homophone -- 維/维 for 為/为's "wéi", 位 for its "wèi", 的 for
either 得's or 地's toneless "de" reading (的 is itself always read "de", so
it's a safe, already-common stand-in), 常 for 長/长's "cháng", 決/决 or 叫
for 覺/觉's "jué"/"jiào", 拆 for 差's "chāi", 勿 for 惡/恶's "wù", and 航
for 行's "háng" -- directly into a speech-only copy of that one verse's
text. The DISPLAYED text
(public/bible/...) is never touched; only public/speech-text/{lang}.json, a
sparse override the app's read-aloud feature consults before handing text to
the TTS engine (see src/lib/speechOverrides.ts) -- a verse/book/chapter
missing from that file just means nothing needed overriding there, not
missing data.

為/为's classification rules were built by directly sampling real occurrences
in THIS corpus (not generic Chinese), then validated with THREE full rounds
of hand-checking 20 random samples from each of the wei2/wei4 buckets (60
checks total), fixing every false positive found each round, converging to
100% accuracy in the last two rounds. About 80% of all 7,951 occurrences get
classified; the remaining ~20% are deliberately left unclassified (and thus
unchanged) rather than guessed at, since a wrong substitution is worse than
the status quo the OS's own voice already gives. Known, deliberately-accepted
gaps (safe misses, not errors): split verb-object-為-complement constructions
where something sits between the governing verb and 為 (e.g. "稱...為..."
with a name in between, or "以...為..." with an object in between -- only the
immediately-adjacent case is checked); and any predicate-complement noun not
in this specific list (e.g. "為肢體", "為首", "為禮物" are real but uncommon
enough not to have been worth adding another trigger character for, given the
risk each added following-noun character brings of colliding with an
unrelated "為+that noun+verb" beneficiary construction elsewhere -- see
WEI2_FOLLOWING's own comment for three confirmed examples of exactly that).

得 and 地's own rules were built the same way (sampling this corpus directly,
not generic Chinese) but turned out much more tractable than 為/为: unlike
為/为, each of these two has one overwhelmingly dominant reading (得's "dé",
confirmed correct by default in every non-whitelisted sample checked; 地's
"dì", same), so the rules only need to flag the specific minority pattern --
a small closed set of fixed 得-compounds (覺得/記得/懂得/免得/算不得/對得起/
etc. -- see DE_FIXED_COMPOUNDS) plus the "V得住/V得起" potential-complement
infix, and for 地, reduplication immediately before it (慢慢地/遠遠地/歡歡喜
喜地) plus a small whitelist for the few adverbials that aren't built by
reduplication (再三地/一味地/殷勤地/etc. -- see DE_ADVERBIAL_PRECEDING_*).
Both were cross-checked against plain pypinyin's own predictions on real
samples from this corpus first: it got roughly a third of a 得 sample wrong
and effectively 100% of genuine adverbial 地 wrong (always defaulting to
"dì"), confirming the OS voice needs this same kind of targeted correction,
not just for 為/为.

得's own rules were later revisited and expanded after a reader reported it
still sounding wrong "a lot" despite the DE_FIXED_COMPOUNDS/
DE_POTENTIAL_ZHU_PRECEDING coverage above. The real gap: Chinese has a fully
productive "V得C" degree/manner/potential-complement construction (any
content verb plus 得 plus a result/manner word -- 吃得飽足/吃得饱足 "ate
until full", 看得清楚 "see clearly", 走得慢 "go slowly") that a closed
compound whitelist can only ever catch a sliver of. Sampling this corpus
directly (not guessing from modern-conversation vocabulary, which this
ancient-narrative/poetic/epistolary text doesn't share) found ten verbs
where 得 immediately following is this construction with zero exceptions --
see DE_COMPLEMENT_OPEN_VERBS, gated on the verb alone. The older
DE_POTENTIAL_ZHU_PRECEDING verb set (站立存忍受敵对对敌) can't be gated the
same way -- 敵/存 are also common last-characters of an unrelated preceding
noun (仇敵得了勝 "the enemy obtained victory": 敵 there just ends "仇敵",
not governing 得 as a complement, confirmed as a real false positive during
validation) -- so it stays gated on a specific result word, now expanded
past the original 住/起 to also cover 穩/稳 and 正直 (站/立得穩, 立得正直),
also found by direct sampling.

長/长 runs the opposite direction from 得/地: here "zhǎng" is the dominant
default (confirmed by testing pypinyin against 25 real samples -- it got all
but one right, defaulting to "zhǎng" for the many fixed titles/compounds that
use it: 長老/長子/族長/軍長/千夫長/祭司長/官長, and verbs like 生長/增長/
長大/長滿), so this classifier flags the "cháng" minority instead: a small
set of fixed "cháng"-leading compounds (長存/長久/長壽/長遠/長闊/長寬/長短/
長頭髮), 延長 (延 immediately precedes), 長 reduplicated with itself (長長,
"very long" -- the adjective-intensifier pattern, not "zhǎngzhǎng", which
isn't idiomatic), and 長 immediately followed by a Chinese numeral describing
a measurement ("長五十肘"). Validated the same way as 得/地: two rounds of 20
real samples each from both the "cháng" and default "zhǎng" buckets, both
converging to 100%.

覺/觉 is handled differently from all four above: a reader flagged "覺得"
(Ecclesiastes 3:18) specifically, and that reading ("jué") is already
unambiguously correct by ordinary grammar -- the same place 得's and 地's own
investigations landed on two separate verses a reader also flagged, which
were left unclassified (and thus unchanged) on the assumption the OS voice's
default already matched the dictionary-correct reading, same as pypinyin's
own output. Given that assumption didn't hold up (the reader still heard a
problem), this one doesn't rely on it at all: at only 111 occurrences total
(both scripts), small enough to check by hand in full rather than sample,
every single one was read and classified -- 36 are "jiào" (睡 somewhere in
the 4 characters immediately before 覺/觉, whether directly adjacent as 睡覺
or split by a short modifier: 睡了長覺/睡不著覺/睡午覺/睡一覺), the other 75
are "jué" (覺得 alone is 30 of them). All 111 are substituted, none left
unclassified -- closing the gap between "correct by grammar" and "read
correctly by this specific engine" entirely, rather than trusting that
assumption a second time.

差 is the odd one out: in this corpus the OS voice's evident single-
character default is "chà" (wrong/off/an error -- matches pypinyin's own
fallback too), but that default is wrong 97% of the time here, since this
corpus is overwhelmingly "God/the king/someone SENT [him/them/a messenger]"
(差遣/差人/差我來/奉差/欽差/當差/差役, "chāi") -- all 366 occurrences were
hand-checked (small enough to review in full), finding only 12 genuine
"chà" verses, each one of five fixed patterns (走差(了)(路)/差錯/差不多/差
路/毫髮不差). So, uniquely among every character here, this substitutes the
DOMINANT reading (chāi, as 拆) and leaves only the 12-verse chà minority
untouched -- see classify_cha's own comment for why its return value means
the opposite of every other classifier in this file.

惡/恶 ("è", evil/wicked -- 惡人/恶人, 罪惡/罪恶, 作惡/作恶, the dominant
reading -- vs "wù", to hate/detest -- 憎惡/憎恶, 恨惡/恨恶, 厭惡/厌恶) runs
the same shape as 得/地/長/长: pypinyin cross-checked against 60 real
samples got 53/60 right, every miss defaulting to è when the truth was wù,
so only the wù minority (confirmed 201 of 1283 occurrences, two rounds of
20-sample validation each converging to 100%) needs flagging, via a single
preceding-character check (憎/恨/厭/厌) plus two narrow guards for 可惡/可恶
("kěwù", detestable) and the 惡惡好善 parallel-idiom in Amos 5:15.

行 ("xíng", to walk/go/do/act/conduct -- overwhelmingly dominant) vs "háng"
(a row/line, or a trade/rank, as in 銀行/银行 "bank", 行伍 "military ranks",
各行手藝人/各行手艺人 "craftsmen of every trade", or a literal row of
objects like 兩行石榴/两行石榴). Only 23 of 3,063 occurrences are háng --
found by an exhaustive full-corpus search for every háng pattern that
actually occurs here (not sampled, given how rare it is), rather than
guessed at from generic Chinese vocabulary; two further 20-sample rounds of
the default/xíng bucket each came back 100%. Plain pypinyin gets only 3 of
the 23 háng occurrences right, defaulting everything (including "bank") to
xíng -- the same failure shape as every other character above.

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


def classify_wei(text, i):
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


# 得 ("dé", to obtain/get/be able/suitable -- by far the dominant reading in
# this corpus) vs "de" (the toneless structural/complement particle, as in
# 覺得/記得/懂得/免得/算不得/對得起, or inserted into a split resultative verb
# like 站得住/對得住). AVSpeechSynthesizer (like plain pypinyin, confirmed by
# testing it directly against real sentences from this corpus before writing
# these rules -- it got roughly a third of a 15-sample 得 check wrong)
# defaults 得 to "dé" and has no notion of the "de" reading at all, so this
# only needs to substitute the LESS common "de" occurrences; every other 得
# is left untouched and already reads correctly.
#
# A small, closed set of fixed two/three-character compounds account for
# nearly all the "de" occurrences actually found in this corpus (confirmed by
# frequency-counting every real 得-adjacent string here, not guessed at) --
# built as a whitelist rather than a grammatical parser, same spirit as the
# 為/为 rules above.
DE_FIXED_COMPOUNDS = {
    "zh-hant": ["曉得", "免得", "覺得", "認得", "使得", "懂得", "記得", "由得",
                "算不得", "巴不得", "恨不得", "捨不得", "由不得",
                "對得起", "對得住", "當得起"],
    "zh-hans": ["晓得", "免得", "觉得", "认得", "使得", "懂得", "记得", "由得",
                "算不得", "巴不得", "恨不得", "舍不得", "由不得",
                "对得起", "对得住", "当得起"],
}

# 彼得(Peter)/羅得·罗得(Lot)/路得(Ruth)/迦得(Gad): proper nouns ending in
# 得, always "dé" as part of the name -- checked first and unconditionally,
# since one of these names immediately followed by a verb (彼得起來/彼得住了)
# would otherwise spuriously match the "得住"/"得起" pattern below (that
# pattern needs the character immediately before 得 to be a verb forming a
# split resultative compound with it, which these aren't).
NAME_GUARD_DE = {"zh-hant": set("彼羅路迦"), "zh-hans": set("彼罗路迦")}

# "V得住"/"V得起" (潛在補語 potential-complement infix, "can manage to V"):
# confirmed in this corpus as 站/立得住 ("can stand firm"), 存/忍/受/敵/對得住
# ("can retain/endure/withstand/face"), and 當/對得起 (already covered above
# as fixed compounds since they're common enough to spell out in full) --
# excludes 不得住/不得起 (the negated MODAL "不得", "forbidden to", a
# different construction entirely, already correctly read as "dé" by
# default) and the NAME_GUARD_DE names above. NOT safe to gate on the verb
# alone (unlike DE_COMPLEMENT_OPEN_VERBS below): 敵/存 are also commonly the
# LAST character of an unrelated preceding noun (仇敵得了勝/仇敵得平安,
# "the enemy obtained victory/peace" -- 敵 there just ends "仇敵", 存得糧的
# instead ends the noun before an unrelated new clause), confirmed as real
# false positives during validation -- so this stays gated on a specific
# confirmed result word, expanded past the original 住/起 to also cover
# 穩/稳 (站/立得穩, found directly in this corpus: 1 Corinthians 10:12/
# 16:13, 1 Thessalonians 3:8, 2 Thessalonians 2:15, Colossians 4:12,
# Galatians 5:1, Philippians 1:27/4:1) and 正直 (立得正直, Psalm 20:8).
DE_POTENTIAL_ZHU_PRECEDING = set("站立存忍受敵对对敌")
DE_POTENTIAL_ZHU_RESULTS = ["住", "起", "穩", "稳", "正直"]

# General "V得C" degree/manner/potential complement (得 attaches a content
# verb to a result/manner description -- 吃得飽足/吃得饱足 "ate until full",
# 看得清楚 "see clearly", 行得慢 "go slowly", 睡得香甜 "slept soundly"), as
# opposed to 得 starting a brand-new clause as the ordinary verb "to obtain"
# right after an unrelated preceding character. Exhaustively checked, not
# sampled: only 37 occurrences per script, small enough to review every
# one by hand, and every single occurrence of 得 immediately after one of
# these ten verbs in this corpus is this complement construction, with zero
# exceptions -- so, unlike DE_POTENTIAL_ZHU_PRECEDING above, these are
# gated on the preceding verb alone, whatever complement follows. 吃得飽足
# alone is 13 of the 37.
DE_COMPLEMENT_OPEN_VERBS = set("吃看聽听說说走跑睡行容")


def classify_de(text, i, lang):
    """i is the index of 得. Returns True if this occurrence should become
    the toneless "de" reading, False to leave it as the default "dé"."""
    before = text[i - 1] if i > 0 else ""
    if before in NAME_GUARD_DE[lang]:
        return False
    for compound in DE_FIXED_COMPOUNDS[lang]:
        pos = compound.index("得")
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return True
    if before in DE_COMPLEMENT_OPEN_VERBS:
        return True
    for result in DE_POTENTIAL_ZHU_RESULTS:
        if before in DE_POTENTIAL_ZHU_PRECEDING and text[i + 1 : i + 1 + len(result)] == result:
            return True
    return False


# 地 ("dì", earth/ground/land/place -- the dominant reading, confirmed: every
# one of a random sample of plain nominal occurrences read correctly by
# default) vs "de" (the toneless adverbial particle, "-ly", as in 慢慢地/
# 恳切地/歡歡喜喜地). Confirmed by testing plain pypinyin directly against
# every genuine adverbial 地 found in this corpus: it got 100% of them wrong
# (always defaulting to "dì"), while every genuinely nominal 地 it was tried
# against came back correct -- so, same shape as 得 above, this only needs to
# flag the adverbial minority.
#
# Chinese adverbials of this form are built either by reduplicating a
# character immediately before 地 (慢慢地/輕輕地/遠遠地/好好地-- and this
# reliably catches 4-character AABB reduplications too, like 歡歡喜喜地/誠誠
#實實地, since their own last two characters before 地 are themselves a
# reduplicated pair) or, for the handful that aren't built by reduplication
# at all, a small whitelist of the specific ones actually found in this
# corpus (再三/一味/殷勤/盡力/懇切/誠實, plus three longer non-reduplicated
# ones: 滿面含羞/自言自語/悶悶不樂).
DE_ADVERBIAL_PRECEDING_2CHAR = {
    "zh-hant": ["再三", "一味", "殷勤", "盡力", "懇切", "誠實"],
    "zh-hans": ["再三", "一味", "殷勤", "尽力", "恳切", "诚实"],
}
DE_ADVERBIAL_PRECEDING_4CHAR = {
    "zh-hant": ["滿面含羞", "自言自語", "悶悶不樂"],
    "zh-hans": ["满面含羞", "自言自语", "闷闷不乐"],
}

# Two confirmed false positives a reduplication check alone would create,
# both place names that happen to end in two identical characters right
# before 地 -- "迦南南地" (Canaan's own name ends in 南, immediately followed
# by the unrelated word 南地 "south country/Negev") and "加利利地" (Galilee's
# transliteration happens to end in 利利, immediately followed by the nominal
# 地 "land of Galilee", not an adverb). Found by actually sampling the
# reduplication matches against this corpus, not guessed at -- a 20-sample
# validation round caught the Galilee case specifically.
DI_ADVERBIAL_FALSE_POSITIVES = {
    "zh-hant": ["迦南南", "加利利"],
    "zh-hans": ["迦南南", "加利利"],
}


def classify_di(text, i, lang):
    """i is the index of 地. Returns True for the adverbial "de" reading,
    False to leave it as the default "dì"."""
    if i >= 3 and text[i - 3 : i] in DI_ADVERBIAL_FALSE_POSITIVES[lang]:
        return False
    if i >= 2 and text[i - 2] == text[i - 1]:
        return True
    for compound in DE_ADVERBIAL_PRECEDING_2CHAR[lang]:
        if text[i - 2 : i] == compound:
            return True
    for compound in DE_ADVERBIAL_PRECEDING_4CHAR[lang]:
        if text[i - 4 : i] == compound:
            return True
    return False


# 兒/儿 ("ér", child/son): this one isn't a polyphone at all -- 兒/儿 only has
# this one reading -- so it's not in the same family as the three above. A
# reader reported it (specifically in "我兒/我儿", "my son", a vocative
# address repeated constantly through Proverbs and the Genesis/Samuel/Kings
# narratives) sounding clipped, "almost skipping", not mispronounced as a
# different word. No official source confirms the exact mechanism (checked:
# no Apple Developer Forums report matches this precisely), but the likely
# explanation is erhua (兒化) over-detection: AVSpeechSynthesizer's Mandarin
# front-end has to decide whether a trailing 兒/儿 is the real, standalone
# word "child" or the retroflex -r suffix that FUSES into and shortens the
# preceding syllable in words like 哪兒/那兒/一點兒 -- and when it guesses
# wrong, the audible result is exactly a clipped, swallowed syllable, which
# matches what was reported. 我兒/我儿 (64 occurrences, confirmed by counting
# every one directly) is the one confirmed-affected case; the far more common
# 兒子/兒女/兒婦/兒孫 compounds (儿子 alone is 2,421 occurrences) were not
# reported as a problem and are left untouched here -- in those, 兒/儿 is the
# compound's own first syllable, not a suffix fused onto what comes before it,
# so there's no reason to expect the same failure mode, and touching several
# thousand correctly-read occurrences to fix one wouldn't be a safe trade.
# Substituted with 而 ("ér", "and yet/moreover") -- same reading, never
# involved in 兒化 at all, so it can't trigger whatever this is.
ER_CHAR = {"zh-hant": "兒", "zh-hans": "儿"}
ER_NOT_FOLLOWED_BY = set("子女婦妇孫孙")


def classify_er(text, i, lang):
    """i is the index of 兒/儿. True for the standalone "my son/child"
    vocative (我兒/我儿, not part of a compound like 兒子/兒女/兒婦/兒孫)."""
    if i < 1 or text[i - 1] != "我":
        return False
    nxt = text[i + 1] if i + 1 < len(text) else ""
    return nxt not in ER_NOT_FOLLOWED_BY


# 長/长 ("cháng", long/length/lasting, vs "zhǎng", chief/elder/to grow): the
# other direction from 得/地/兒 above -- here the DOMINANT default (confirmed
# by testing plain pypinyin against 25 real samples from this corpus: it
# guessed "zhǎng" for all but 2, and was only actually wrong on one of those)
# is "zhǎng", driven by how many common fixed titles/compounds end or start
# with it (長老/長子/族長/軍長/千夫長/百夫長/祭司長/護衛長/官長, and verbs
# like 生長/增長/長大/長滿/長大痲瘋 "to grow/develop"). So this classifier
# flags the "cháng" minority instead: a small set of fixed "cháng-leading"
# compounds (長存/長久/長壽/長遠/長闊/長寬/長短), 延長 (延 immediately
# precedes), and 長 immediately followed by a Chinese numeral describing a
# measurement ("長五十肘", "50 cubits long") -- guarded against the one
# confirmed false-positive pattern a bare numeral check would create, a
# title ending in 長 immediately followed by an unrelated head-count ("官長
# 一百五十人", "150 officers", not "150 cubits long").
#
# 年長/年长 is genuinely ambiguous in this corpus on its own: "必年長日久"
# ("shall prolong his days", paired with the parallel 日久 "days enduring")
# is "cháng", but "也要順服年長的"/"從年長的起" ("the elderly") is "zhǎng" --
# distinguished by what immediately follows (日 vs 的).
#
# 長頭髮/长头发 ("long hair", 1 Corinthians 11) is its own fixed exception --
# "長" followed by "頭髮/头发" isn't a numeral measurement and wouldn't match
# any rule above, but it's unambiguously "cháng" (describing hair length),
# not "zhǎng" (which "頭髮長成/头发长成" elsewhere in this corpus genuinely
# is -- "hair GREW [to maturity]", a different verb entirely; left
# unclassified/default on purpose).
#
# 長長/长长 (長 reduplicated with itself, as in "頭髮長長"/"枝條長長", hair or
# branches described as "very long") is the adjective-intensifier
# reduplication pattern (cf. 慢慢/輕輕 elsewhere in this app's own 地
# rules) -- always "chángcháng", never "zhǎngzhǎng" (reduplicating "to grow"
# this way isn't idiomatic Chinese), so both characters in the pair are
# "cháng".
CHANG_LEADING = {
    "zh-hant": ["長存", "長久", "長壽", "長遠", "長闊", "長寬", "長短", "長頭髮"],
    "zh-hans": ["长存", "长久", "长寿", "长远", "长阔", "长宽", "长短", "长头发"],
}
CHANG_TRAILING_PRECEDING = {"zh-hant": "延", "zh-hans": "延"}
CHANG_NUMBERS = set("一二三四五六七八九十百千萬万兩两")
CHANG_TITLE_GUARD = {"zh-hant": set("族夫官司軍伶省衛"), "zh-hans": set("族夫官司军伶省卫")}
CHANG_CHAR = {"zh-hant": "長", "zh-hans": "长"}


def classify_chang(text, i, lang):
    """i is the index of 長/长. True for the "cháng" reading, False to leave
    it as the default "zhǎng"."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    char = CHANG_CHAR[lang]
    if before == char or after1 == char:
        return True
    if before == "年" and after1 == "日":
        return True
    if any(text[i : i + len(c)] == c for c in CHANG_LEADING[lang]):
        return True
    if before == CHANG_TRAILING_PRECEDING[lang]:
        return True
    if after1 in CHANG_NUMBERS and before not in CHANG_TITLE_GUARD[lang]:
        return True
    return False


# 覺/觉 ("jué", to feel/perceive/sense -- 覺得/自覺/不覺/知覺/覺悟/甚覺,
# etc. -- vs "jiào", sleep -- 睡覺 and nothing else): a reader flagged
# "覺得" (Ecclesiastes 3:18) sounding wrong -- the "jué" reading there is
# itself unambiguously correct by any dictionary or grammar, so rather than
# leave this one unclassified on the assumption the OS voice already
# defaults it correctly (which is what the 得/地 investigation earlier
# assumed, for two verses that likewise turned out to already be correct by
# grammar, yet were still reported as wrong), this corpus is small enough
# (111 occurrences total, both scripts) to classify and substitute
# EVERY occurrence explicitly, both readings, closing the gap between
# "should be correct by grammar" and "is actually read correctly by this
# specific engine" entirely rather than trusting an assumption about its
# default a second time. Exhaustively hand-checked all 111 (not sampled):
# all 36 "jiào" occurrences have 睡 somewhere in the 4 characters right
# before 覺/觉 (直接 adjacent 睡覺, or split by a short modifier -- 睡了長
# 覺/睡不著覺/睡午覺/睡一覺); the remaining 75 are "jué" (覺得 alone
# accounts for 30 of them). 100% classified, zero left unclassified.
JUE_CHAR = {"zh-hant": "覺", "zh-hans": "觉"}


def classify_jue(text, i):
    """i is the index of 覺/觉. Returns 'jiao' if 睡 appears anywhere in the
    4 characters immediately before it, else 'jue'."""
    return "jiao" if "睡" in text[max(0, i - 4) : i] else "jue"


# 差 ("chāi", to send/dispatch/an envoy on duty -- 差遣/差人/差我來/奉差/
# 欽差/當差/差役, by far the dominant meaning in this corpus -- vs "chà",
# wrong/off/an error -- 走差(了)(路)/差錯/差不多/毫髮不差, a small minority).
# Opposite shape from 得/地/長/长: there the OS voice's single-character
# default (confirmed via pypinyin, which defaults an isolated 差 to "chà"
# the same way) was usually already right and only a minority needed
# overriding; here that same default is wrong 97% of the time in this
# corpus, so this substitutes the dominant "chāi" reading and leaves only
# the 12 genuine "chà" occurrences (out of 366 total, all hand-checked)
# untouched.
def classify_cha(text, i):
    """i is the index of 差. Returns True if this occurrence should become
    the "chāi" (send/dispatch) reading, False to leave it as the default
    "chà" (wrong/error) reading -- the reverse of every other classifier in
    this file, where True means "needs no change" is the uncommon case."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    after2 = text[i + 1 : i + 3]
    if before == "走":
        return False
    if after1 in ("錯", "错"):
        return False
    if after2 == "不多":
        return False
    if after1 == "路":
        return False
    if before == "不":
        return False
    return True


# 惡/恶 ("è", evil/wicked -- 惡人/恶人, 罪惡/罪恶, 作惡/作恶, by far the
# dominant reading -- vs "wù", to hate/detest -- 憎惡/憎恶, 恨惡/恨恶,
# 厭惡/厌恶, 可憎惡/可憎恶, all meaning "to hate/detest"). pypinyin
# cross-check on 60 real samples: 53/60 right, every miss defaulting to è
# when the truth was wù -- same shape as 得/地/長/长, so only the wù
# minority needs flagging.
E_WU_PRECEDING = set("憎恨厭厌")  # 厭/厌 both included -- classify_e takes
# no lang parameter, so this set must hold both scripts' forms directly
# (憎/恨 happen to be unchanged by simplification, but 厭 isn't)


def classify_e(text, i):
    """i is the index of 惡/恶. True for the "wù" reading, False to leave
    it as the default "è"."""
    before = text[i - 1] if i > 0 else ""
    if before in E_WU_PRECEDING:
        return True
    # 可惡/可恶 ("kěwù", detestable) -- but not when 可 is really "不可"
    # attaching to a SEPARATE word, 惡待/恶待 ("èdài", to mistreat): "也不
    # 可惡待我的先知" is "不可/惡待", not "不/可惡/待". Confirmed both
    # patterns occur in this corpus (4 total "可"-preceded occurrences,
    # 2 of each), so the 惡待 guard is load-bearing, not hypothetical.
    if before == "可" and text[i : i + 2] != "惡待" and text[i : i + 2] != "恶待":
        return True
    # "惡惡好善" (Amos 5:15, "hate evil, love good"): the classical
    # parallel-construction idiom, 1 occurrence in the whole corpus. The
    # FIRST 惡 here means "to hate" (wù); the second is already correctly
    # defaulted to è by the ordinary per-character preceding-char check
    # (its own preceding char is the first 惡, not in E_WU_PRECEDING).
    if text[i : i + 4] in ("惡惡好善", "恶恶好善"):
        return True
    return False


# 行 ("xíng", to walk/go/do/act/conduct -- by far the dominant reading in
# this corpus) vs "háng" (a row/line, or a trade/rank, as in 銀行/行伍/
# 各行手藝人, or a literal row of objects, as in 兩行石榴/第一行是紅寶石).
# Confirmed by two full rounds of 20-sample random review of the default
# bucket (0 found wrong) plus an exhaustive full-corpus search for every
# háng-reading pattern that actually occurs here (not sampled, since only
# 23 of 3,063 occurrences are háng): xíng is left as the untouched default,
# same shape as 得/地/長/长 above.
HANG_NUM_PRECEDING = set("一二三四五六七八九十百千兩两")
HANG_BANK_PRECEDING = {"zh-hant": "銀", "zh-hans": "银"}
HANG_TRADE_WORD = {"zh-hant": "各行手藝人", "zh-hans": "各行手艺人"}


def classify_xing(text, i, lang):
    """i is the index of 行. Returns True for the "háng" reading, False to
    leave it as the default "xíng"."""
    before1 = text[i - 1] if i > 0 else ""
    if before1 in HANG_NUM_PRECEDING:
        return True
    if before1 == HANG_BANK_PRECEDING[lang]:
        return True
    if text[i + 1 : i + 2] == "伍":
        return True
    if text[i - 1 : i + 4] == HANG_TRADE_WORD[lang]:
        return True
    return False


SUBS = {
    "zh-hant": {"wei2": "維", "wei4": "位", "de": "的", "er": "而", "chang": "常", "jue": "決", "jiao": "叫", "chai": "拆", "wu": "勿", "hang": "航"},
    "zh-hans": {"wei2": "维", "wei4": "位", "de": "的", "er": "而", "chang": "常", "jue": "决", "jiao": "叫", "chai": "拆", "wu": "勿", "hang": "航"},
}
CHARS = {"zh-hant": "為得地兒長覺差惡行", "zh-hans": "为得地儿长觉差恶行"}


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
    wei_char = CHARS[lang][0]
    de_char, di_char = "得", "地"  # identical in both scripts, unlike 為/为
    er_char = ER_CHAR[lang]
    chang_char = CHANG_CHAR[lang]
    jue_char = JUE_CHAR[lang]
    cha_char, xing_char = "差", "行"  # identical in both scripts
    e_char = "惡" if lang == "zh-hant" else "恶"
    subs = SUBS[lang]
    overrides = {}
    stats = {
        "wei2": 0, "wei4": 0, "de": 0, "di": 0, "er": 0, "chang": 0, "jue": 0, "jiao": 0,
        "cha": 0, "e": 0, "xing": 0, "verses_changed": 0,
    }
    for book, chapters in load_book_chapters(lang).items():
        for ci, chapter in enumerate(chapters):
            for v in chapter:
                t = v["t"]
                if (
                    wei_char not in t
                    and de_char not in t
                    and di_char not in t
                    and er_char not in t
                    and chang_char not in t
                    and jue_char not in t
                    and cha_char not in t
                    and e_char not in t
                    and xing_char not in t
                ):
                    continue
                new_chars = list(t)
                changed = False
                # Always classified against the ORIGINAL text `t`, never the
                # partially-substituted new_chars -- a substitution earlier
                # in the same verse must never influence a later
                # classification decision.
                for m in re.finditer(wei_char, t):
                    i = m.start()
                    cls = classify_wei(t, i)
                    if cls:
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
                        changed = True
                for m in re.finditer(de_char, t):
                    i = m.start()
                    if classify_de(t, i, lang):
                        new_chars[i] = subs["de"]
                        stats["de"] += 1
                        changed = True
                for m in re.finditer(di_char, t):
                    i = m.start()
                    if classify_di(t, i, lang):
                        new_chars[i] = subs["de"]
                        stats["di"] += 1
                        changed = True
                for m in re.finditer(er_char, t):
                    i = m.start()
                    if classify_er(t, i, lang):
                        new_chars[i] = subs["er"]
                        stats["er"] += 1
                        changed = True
                for m in re.finditer(chang_char, t):
                    i = m.start()
                    if classify_chang(t, i, lang):
                        new_chars[i] = subs["chang"]
                        stats["chang"] += 1
                        changed = True
                for m in re.finditer(jue_char, t):
                    i = m.start()
                    cls = classify_jue(t, i)
                    new_chars[i] = subs[cls]
                    stats[cls] += 1
                    changed = True
                for m in re.finditer(cha_char, t):
                    i = m.start()
                    if classify_cha(t, i):
                        new_chars[i] = subs["chai"]
                        stats["cha"] += 1
                        changed = True
                for m in re.finditer(e_char, t):
                    i = m.start()
                    if classify_e(t, i):
                        new_chars[i] = subs["wu"]
                        stats["e"] += 1
                        changed = True
                for m in re.finditer(xing_char, t):
                    i = m.start()
                    if classify_xing(t, i, lang):
                        new_chars[i] = subs["hang"]
                        stats["xing"] += 1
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
