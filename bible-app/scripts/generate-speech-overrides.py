#!/usr/bin/env python3
"""Generate public/speech-text/{zh-hant,zh-hans}.json: a sparse, read-aloud-
only override for Chinese polyphonic (多音字) characters that a reader found
the OS's own Chinese TTS voices mispronouncing often enough to flag directly.
Sixty characters so far. The first nine, each flagged directly by a reader:
為/为 ("wéi", to be/become/act/serve as, vs "wèi", for/because of/for the
sake of), 得 ("dé", to obtain/get/be able, vs the toneless "de" structural
particle), 地 ("dì", earth/ground/land, vs the toneless "de" adverbial
particle), 長/长 ("cháng", long/length/lasting, vs "zhǎng", chief/elder/to
grow), 覺/觉 ("jué", to feel/perceive, vs "jiào", sleep), 差 ("chāi", to
send/dispatch, vs "chà", wrong/off/an error), 惡/恶 ("è", evil/wicked, vs
"wù", to hate/detest), and 行 ("xíng", to walk/go/do/act, vs "háng", a
row/line or a trade/rank).

The remaining twenty-one were added in one pass after the same reader asked
for a broader proactive sweep rather than flagging characters one at a
time: every common Mandarin polyphone character checked against this
corpus's own real occurrence counts (not a generic frequency list), kept
only when a genuine alternate-reading minority turned out to actually
exist here in meaningful numbers, plus two more (空, 磨) added in a
follow-up sweep after the same question was asked again, plus eleven
more (參/参, 奔, 塞, 倒, 撒, 禁, 解, 便, 扎, 嚼, 哄) added in a third sweep,
plus three more (斗, 占, 脏) found while checking a batch of candidates
the same reader asked about directly, plus six more (擔/担, 盛, 圈, 縫/缝,
興/兴, 量) from the rest of that same batch, plus one more (儹) found
while re-auditing 長/长 after a reader reported it still sounding wrong
in places, plus one more (難/难) flagged directly by a reader, plus five
more (看, 樂/乐, 處/处, 挑, 累) from a sixth, systematic sweep, plus one
more (僕/仆) found while checking a reader-reported verse directly --
sixty characters in
total now. The twenty-one are, roughly in
order of how much of this corpus they touch: 只 (zhī, an animal/object
measure word -- a
zh-hans-only fix, see ZHI_MEASURE_PRECEDING's own comment for why
zh-hant has no ambiguity here at all), 應/应 ("yìng", to respond/fulfill,
vs "yīng", should/ought), 種/种 ("zhòng", to sow/plant, vs "zhǒng", a
kind/seed), 教 ("jiāo", to teach directly, vs "jiào", religion/doctrine --
note the DIRECTION: jiào is the dominant default here, jiāo the rare
exception), 當/当 ("dàng", to treat/regard as, vs "dāng", should/when),
數/数 ("shǔ", to count, vs "shù", a number), 率 ("shuài", to lead --
substituted unconditionally, like 覺/觉, since "lǜ" never occurs in this
corpus at all), 還/还 ("huán", to return/repay, vs "hái", still/yet), 結/结
("jiē", to bear fruit, vs "jié", to tie/conclude), 重 ("chóng", again
[重生, "born again", John 3], vs "zhòng", heavy/important), 喪/丧 ("sāng",
mourning, vs "sàng", to lose), 曾 ("zēng", great-grandparent, vs "céng",
once/already), 強/强 (genuinely three readings: "qiáng" dominant/strong,
"qiǎng" to force, "jiàng" stubborn), 宿 (also three: "sù" dominant/to
lodge, "xiǔ" a night, "xiù" a constellation), 將/将 ("jiàng", a general,
vs "jiāng", will/about to), 相 ("xiàng", appearance/a minister, vs
"xiāng", mutual), 省 ("xǐng", to examine oneself, vs "shěng", a
province), 中 ("zhòng", to be struck/hit, vs "zhōng", middle/among --
kept despite its tiny absolute count since the fix costs nothing extra in
risk), 都 ("dū", a capital city, vs "dōu", all/both), 著 ("zhuó"/"zhù",
notable/to write, vs the toneless "zhe" particle), and 和 (two rare
readings, "hè" to join in song and "huó" to knead/mix with water, vs
"hé", and/peace). The two added afterward: 空 ("kòng", vacant/free space
-- 空地, 空閒/空闲 -- vs "kōng", the dominant empty/hollow/sky/in-vain
default) and 磨 ("mò", a mill, noun -- 推磨, 磨子 -- vs "mó", the dominant
to-grind/rub/sharpen/torment verb default). 給/给, 傳/传, and 冠 were
investigated and deliberately left alone -- see their own notes further
down for why.

The eleven from the third sweep: 參/参 ("shēn", the constellation Orion
in 參星, vs "cān", the dominant default), 奔 ("bèn", to seek refuge with,
only in 投奔, vs "bēn", to run/rush), 塞 (genuinely three readings:
"sāi" dominant/to stuff, "sài" a proper noun, "sè" blocked up), 倒
(genuinely bidirectional, nothing left to a default: "dǎo"
fall/topple/collapse vs "dào" pour/invert plus the adverb
"instead/on the contrary"), 撒 ("sǎ", scattering granular matter -- only
撒種/撒种 to sow, 撒鹽/撒盐 to sprinkle salt, and the "撒的時候/撒的时候"
continuation of the same sowing parable -- vs "sā", the dominant default
confirmed by multiple dictionaries for every Bible proper noun built on
this syllable, 撒謊/撒谎 "lie", 撒歡/撒欢 "frolic", and 撒網/撒网 "cast a
net"), 禁 ("jīn", to endure, only in 情不自禁, vs "jìn", the dominant
default to forbid), 解 ("jiè", to escort a prisoner, a fixed set of
"escort to X" phrasings, vs "jiě", the dominant default to
untie/explain), 便 ("pián", cheap/advantage, only in 便宜, vs "biàn", the
dominant default then/convenient), 扎 (zā, to bind -- a zh-hans-only fix,
mirroring 只's own precedent, since zh-hant already disambiguates this
via the separate character 紮), 嚼 ("jiào", to chew the cud, only in the
fixed dietary-law term 倒嚼, vs "jué", the dominant default to chew), and
哄 (hòng, clamor, only in 哄嚷 -- a zh-hans-only fix, since zh-hant
already disambiguates this via the separate character 鬨). 露, 折,
悶/闷, and 混 were also investigated in this third sweep and
deliberately left alone: each is already fully unambiguous in this
corpus, with zero occurrences of any alternate reading found after an
exhaustive review.

The three found afterward -- 斗, 占, and 脏 -- are all the same
zh-hans-only merge shape as 只/扎/哄: zh-hant keeps each pair fully
unambiguous via two separate characters (鬥 dòu "to fight" vs 斗 dǒu "a
dry-measure unit / the Big Dipper"; 佔 zhàn "to occupy" vs 占 zhān "to
divine", always and only 占卜; 臟 zàng "internal organs" vs 髒 zāng
"dirty"), but zh-hans merges each pair into one glyph. Confirmed in
every case by an exact count match (zh-hans's merged total equals the
sum of zh-hant's two separate characters' counts) before writing the
fix.

The six from the rest of that batch: 擔/担 ("dàn", a burden/load, noun --
only 重擔/重担 and 擔子/担子 -- vs "dān", the dominant default to carry/
bear/undertake), 盛 ("chéng", to hold/contain/serve a substance, verb --
盛水/盛酒/盛滿/盛满 -- vs "shèng", the dominant default flourishing/
abundant adjective -- 強盛/强盛, 豐盛/丰盛, 盛行), 圈 ("juàn", a pen/fold
for livestock -- 羊圈 "sheepfold" is confirmed juàn, not quān, by
standard dictionaries -- vs "quān", the dominant default circle/ring,
or the 圈套 "trap" idiom; a third reading, "juān" to confine, was
investigated for three figurative Galatians/Romans verses and declined,
the same bar 給/给 and 傳/传 didn't clear), 縫/缝 (genuinely bidirectional
like 倒: "féng" to sew vs "fèng" a seam/crack, an exact 8/8 split), 興/兴
("xìng", mood/happy, only in 高興/高兴 -- vs "xīng", the dominant default
to rise/flourish/begin), and 量 (genuinely bidirectional like 倒: "liàng"
an amount/capacity noun vs "liáng" to measure, a verb, a near-even
136/127 split). Two more from this same round of candidates, 畜 and 切,
were investigated and declined: 畜's only candidate alternate reading
(xù, to raise/rear animals) never occurs in this corpus at all, the
same shape as 冠; and 切's own alternate reading (qiē, to cut, 11 of
1554 occurrences) is real but has no safe single-character homophone
substitute available in standard Mandarin at all -- a known, documented
gap rather than a risky forced fix.

長/长's own original fix (see the first nine, above) was re-audited after
a reader reported it still sounding wrong in places, by grouping every
real occurrence in this corpus by its immediate context and checking
each group by hand rather than sampling. Found and fixed four more
genuine "cháng" patterns the original rule set had missed entirely: 長
處/长处 ("merit/strong point") and 長衣/长衣 ("a long robe") added to the
existing cháng-leading compound list; 甚長/甚长 ("so/very long"), 很長/
很长 ("very long"), and 拖長/拖长 ("drawn out/lengthened") added to the
existing cháng-trailing preceding-character set; and two rare,
single-occurrence fixed phrases (多寬多長/多宽多长 "how wide and how
long", 樹大條長/树大条长 "the tree was tall, its branches long") handled
as their own one-off literal whitelist. The same re-audit also surfaced
a different kind of bug entirely: 儹 (zǎn, "to accumulate/save up",
always in 積儹/积儹 "to lay up [treasure]", Matthew 6:19,20 and James
5:3) is an archaic, 19th-century-Union-Version-specific variant
character for the modern standard 攢/攒 -- rare enough that this app's
real TTS voices apparently mispronounce it even though pypinyin's own
dictionary happens to have it right, so it's substituted unconditionally
with the modern standard character for the same word and reading.

難/难 ("nán", difficult/hard -- 困難/困难, 難過/难过, 難道/难道, 難以/难以,
etc. -- vs "nàn", disaster/calamity/suffering -- 災難/灾难, 患難/患难,
苦難/苦难, 急難/急难, etc., plus a third bucket of proper nouns built on
this syllable, always "nán") was flagged directly by a reader (急難/急难,
Psalm 22:11). Genuinely bidirectional like 倒/縫/缝/量 -- 487 occurrences,
256 nàn / 172 nán / 59 proper-noun, nothing left to a default. This is
the one character in this whole file substituted with a whole-word
synonym rather than a single-character homophone: there is no common,
everyday single-character homophone for "nàn" in standard Mandarin (an
exhaustive search found only an obscure name-only character, 婻, as a
last resort -- tried first, but it shipped for a while before a reader
reported 難/难 still mispronounced in many places, traced to exactly
this: 婻 is unknown to real device TTS voices, which fall back to its
phonetic component 南's own "nán" reading, the very bug this exists to
avoid). See nan4_substitution's own comment for the word-by-word
synonym list this was replaced with, and classify_nan's own comment for
the full reasoning and the five coincidental leading/trailing-compound
collisions (e.g. 苦難/苦难 immediately followed by 擔憂/担忧 or 得以, which
would otherwise wrongly split as 難擔/难担 or 難得/难得) that had to be
resolved first.

The five from a sixth, systematic sweep -- this time checking a broad
set of common Mandarin polyphones against this corpus's own real
occurrence counts directly, rather than relying only on characters
flagged by name: 看 ("kān", to watch over/guard/tend -- 看守, 看門/看门,
看管 -- vs "kàn", the dominant default to see/look/watch), 樂/乐 ("yuè",
music -- 樂器/乐器, 奏樂/奏乐, 作樂/作乐 -- vs "lè", the dominant default
happy/joyful), 處/处 ("chǔ", to handle/deal with/be situated -- 處事/
处事, 處死/处死, 處治/处治, 相處/相处, only 8 of 812 occurrences, kept
despite the tiny count since it's exhaustively enumerable and costs
nothing extra in risk, the same reasoning as 中's own small-count fix),
挑 ("tiǎo", to incite/provoke/stir up -- 挑唆, 挑啟爭端/挑起爭端 "stir up
strife", 挑旺 "fan into flame" -- vs "tiāo", the dominant default to
select/carry/pick out), and 累 (a genuine three-way split, plus a
zh-hans-only fourth merged-in reading: default "lèi" tired/burdened,
"lěi" to accumulate/implicate -- 連累/连累, 累代 -- and "léi" entangled/
piled-up/burdensome -- 累贅/累赘, 纏累/缠累, and in zh-hans only the
merged-in reading of the separate traditional character 纍, the same
zh-hans-only merge shape as 只/扎/哄/斗/占/脏).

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

Approach: classify every occurrence of each of these characters in the
actual verse text by its immediate surrounding context, then substitute an
unambiguous homophone -- 維/维 for 為/为's "wéi", 位 for its "wèi", 的 for
either 得's or 地's toneless "de" reading (的 is itself always read "de", so
it's a safe, already-common stand-in), 常 for 長/长's "cháng", 決/决 or 叫
for 覺/觉's "jué"/"jiào", 拆 for 差's "chāi", 勿 for 惡/恶's "wù", 航
for 行's "háng", and one further unambiguous homophone per each of the
twenty-one later characters/readings (documented in SUBS, and individually
in the comment right above each one's own classify_X function below) --
directly into a speech-only copy of that one verse's text. The DISPLAYED text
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
#
# A reader reported 得 "still doesn't sound right" in places even after
# this V得C rule and the potential-complement rule above shipped. A full
# re-sweep of every real occurrence in both scripts (3,204 each -- grouped
# by immediate preceding/following context, not sampled) found this same
# shape missed ten more verbs entirely, all exhaustively checked the same
# way as the original ten -- every occurrence of 得 right after one of
# them in this corpus is this complement construction, zero exceptions:
# 追得上/追得上追不上 ("catch up to"/"catch up or not", 1 Samuel 30:8) and
# 追得火急 ("hotly pursue", Psalm 10:2); 救得回來/救得回来 ("can rescue and
# bring back", 1 Samuel 30:8, the same verse as 追得上); 夢解得好/梦解得好
# ("interpreted the dream well", Genesis 41:16); (修)造得與從前一樣/(修)
# 造得与从前一样 ("rebuilt to be just like before", 2 Chr 24:13), 造得像
# 閃電/造得像闪电 ("made [sharp] like lightning", Ezekiel 21:15), and 蓋
# 造得好/盖造得好 ("built well", Luke 6:48); 銲得好
# ("soldered well", Isaiah 41:7); 磨得很細/磨得很细 ("ground very fine",
# Deut 9:21), 磨得粉碎 ("ground to powder", Exodus 32:20), and 磨得尖利
# ("sharpened", Ezekiel 21:15, the same verse as 造得像閃電); 砸得粉碎
# (Daniel 2:35) and 砸得稀爛/砸得稀烂 (Matt 21:44, Luke 20:18); 打得粉碎
# (Isaiah 30:14, Rev 2:27); and the degree-complement shape (adjective,
# not verb, +得+result -- 高得頂天/高得顶天 "so tall it reaches the sky",
# Deut 1:28/9:1, Dan 4:11/4:20, and 高得使我們不能攻取的/高得使我们不能攻
# 取的 "so tall we couldn't capture it", Deut 2:36). 穿得暖 ("dressed
# warmly", James 2:16) rounds out the batch, parallel to the already-
# covered 吃得飽足/吃得饱足 in the very same verse ("穿得暖，吃得飽」/"穿得
# 暖，吃得饱」).
DE_COMPLEMENT_OPEN_VERBS = set("吃看聽听說说走跑睡行容追救解造銲磨砸打高穿")

# "Adj得多" comparative degree complement ("much more Adj than..."), found
# in the same re-sweep as the ten verbs above -- distinct from 得 as the
# ordinary verb "obtain" followed by a quantity noun (得多少 "obtain how
# much", 1 Samuel 30:22; 得多國為業/得多国为业 "obtain many nations as a
# possession", Isaiah 54:3), which stay at the default "dé" and are NOT
# included here. Only two genuine occurrences in this corpus, both
# one-offs: 強盛得多/强盛得多 ("much stronger", of Isaac and Abimelech,
# Genesis 26:16) and 貴重得多/贵重得多 ("much more valuable [than birds]",
# Matthew 6:26).
DE_DEGREE_FIXED_PHRASES = {
    "zh-hant": ["強盛得多", "貴重得多"],
    "zh-hans": ["强盛得多", "贵重得多"],
}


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
    for compound in DE_DEGREE_FIXED_PHRASES[lang]:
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
#
# A reader reported 長/长 still sounding wrong in places after the original
# fix above shipped. A full audit of every real occurrence in this corpus
# (grouping by immediate before/after context, not sampling) found four
# more genuine "cháng" patterns the original rule set missed entirely,
# all now covered below: 長處/长处 ("merit/strong point", Eccl 6:8, Rom
# 3:1, Matt 5:47 -- added to CHANG_LEADING) and 長衣/长衣 ("a long robe",
# Mark 12:38, Luke 20:46, 1 Sam 28:14, Isa 47:2, Rev 1:13 -- also added to
# CHANG_LEADING); 甚長/甚长 ("so/very long", 1 Kings 8:8, 2 Chr 5:9, Ps
# 129:3), 很長/很长 ("very long", of the Pharisees' prayers, Matt 23:14,
# Mark 12:40, Luke 20:47), and 拖長/拖长 ("drawn out/lengthened" -- a
# trumpet blast in Josh 6:5/Exo 19:13, evening shadows in Jer 6:4) --
# CHANG_TRAILING_PRECEDING generalized from the single character 延 to a
# small set, confirmed by direct count that none of 甚/很/拖 ever precedes
# the "zhǎng" reading anywhere else in this corpus (3/3, 3/3, 3/3 all
# "cháng"). Two more are rare, single-occurrence fixed phrases, handled as
# their own literal whitelist since neither fits any pattern above: 多寬
# 多長/多宽多长 ("how wide and how long", Zechariah 2:2 -- genuinely
# ambiguous from "多" alone, since "許多長大痲瘋的"/"许多长大痲疯的", Luke
# 4:27, coincidentally also has "多" immediately before 長/长 but is really
# 許多/许多 "many" followed by the unrelated verb 長大痲瘋/长大痲疯 "to
# develop leprosy" -- zhǎng, correctly left at the default); and 樹大條長/
# 树大条长 ("the tree was tall, its branches/boughs long", Ezekiel 31:7).
CHANG_LEADING = {
    "zh-hant": ["長存", "長久", "長壽", "長遠", "長闊", "長寬", "長短", "長頭髮", "長處", "長衣", "長、寬"],
    "zh-hans": ["长存", "长久", "长寿", "长远", "长阔", "长宽", "长短", "长头发", "长处", "长衣", "长、宽"],
}
CHANG_TRAILING_PRECEDING = {"zh-hant": set("延甚很拖"), "zh-hans": set("延甚很拖")}
# A further reader report that 長/长 was "still" wrong in places, even
# after the two rounds of fixes above (see this file's own CHANGELOG-style
# comments in vite.config.ts for v12/v17), led to a third full re-sweep --
# every real occurrence in both scripts (1,472 each), not sampled, grouped
# by context. Found seven more genuine one-off "cháng" occurrences the
# rules above don't and can't generalize safely (each checked for
# uniqueness across the whole corpus before adding): 太長/太长 ("too
# long[a way]", Deut 14:24), 至長/至长 ("[plagues] of long continuance",
# part of "至大至長"/"至大至长", Deut 28:59), 過長/过长 ("[a period]
# lasting too long", Lev 15:25), 其長/其长 ("the length thereof", a noun
# use, Ezek 48:21), 翎毛長/翎毛长 ("[its] pinions long", describing an
# eagle, Ezek 17:3), 比地長/比地长 ("longer than the earth" -- a
# comparative, "比地長，比海寬"/"比地长，比海宽", Job 11:9), and 生命不長/
# 生命不长 ("my life is not long", Psalm 39:4 -- NOT the already-covered
# 不長久/不长久 "not long-lasting" shape, which has no 久 here). Also
# 長、寬/长、宽 (added to CHANG_LEADING above): the SAME noun enumeration
# "長寬一樣"/"长宽一样" earlier in Rev 21:16 already matches CHANG_LEADING's
# own 長寬/长宽 entry, but the verse repeats it as "長、寬、高"/"长、宽、
# 高" with an enumerating comma breaking up the adjacent-character match.
CHANG_ONEOFF = {
    "zh-hant": ["多寬多長", "樹大條長", "太長", "至長", "過長", "其長", "翎毛長", "比地長", "生命不長", "所餘長"],
    "zh-hans": ["多宽多长", "树大条长", "太长", "至长", "过长", "其长", "翎毛长", "比地长", "生命不长", "所余长"],
}
CHANG_NUMBERS = set("一二三四五六七八九十百千萬万兩两")
CHANG_TITLE_GUARD = {"zh-hant": set("族夫官司軍伶省衛"), "zh-hans": set("族夫官司军伶省卫")}
CHANG_CHAR = {"zh-hant": "長", "zh-hans": "长"}

# 伶長/伶长 ("líng zhǎng", the Psalm-heading title "choir director" -- 57
# occurrences, all in Psalm superscriptions, e.g. "交與伶長"/"交与伶长").
# classify_chang already correctly defaults bare 長/长 here to the "zhǎng"
# reading (confirmed against pypinyin's own phrase dictionary), unlike the
# "cháng" cases substituted above -- but a reader reported this specific
# word still sounding wrong on a real device at Psalm 36:1. Like 僕/仆's
# own pú/pū case, this is a spot where leaving the (linguistically
# correct) reading as an UNMARKED default isn't safe to assume: 伶長 is
# rare/archaic enough -- unlike a common modern "長" compound such as
# 省長 ("governor") -- that a real OS voice's own lexicon may not
# recognize it as a word at all, and fall back to bare 長/长's own
# single-character primary reading, "cháng", instead of "zhǎng". So
# "伶長"/"伶长" is substituted explicitly, to 掌 (unambiguous, always
# "zhǎng", as in 掌握/鼓掌, 掌管), rather than left to the voice's guess.
LING_ZHANG_PRECEDING = "伶"


def classify_chang(text, i, lang):
    """i is the index of 長/长. Returns "chang" for the "cháng" reading,
    "zhang3" for the one explicitly-marked "zhǎng" case (伶長/伶长, see the
    comment above), or None to leave everything else at the default
    "zhǎng" reading."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    char = CHANG_CHAR[lang]
    if before == char or after1 == char:
        return "chang"
    if before == "年" and after1 == "日":
        return "chang"
    if any(text[i : i + len(c)] == c for c in CHANG_LEADING[lang]):
        return "chang"
    if before in CHANG_TRAILING_PRECEDING[lang]:
        return "chang"
    if any(text[i - len(w) + 1 : i + 1] == w for w in CHANG_ONEOFF[lang]):
        return "chang"
    if after1 in CHANG_NUMBERS and before not in CHANG_TITLE_GUARD[lang]:
        return "chang"
    if before == LING_ZHANG_PRECEDING:
        return "zhang3"
    return None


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
    # "惡善好惡" (Micah 3:2, "hate the good, and love the evil") -- the
    # mirror-image parallel idiom, also 1 occurrence, same shape as
    # "惡惡好善" above: the FIRST 惡 here means "to hate" (wù). Unlike
    # "惡惡好善" above, this one's SECOND 惡 needed its own check too --
    # see e_force_e_substitution below for why (simplified only; hào
    # itself, the 好 in between, is a separate bug, fixed in
    # HAO4_TRAILING below).
    if text[i : i + 4] in ("惡善好惡", "恶善好恶"):
        return True
    return False


# Micah 3:2's SECOND 惡/恶 (the one at the very end of "惡善好惡"/
# "恶善好恶", the object "evil" being loved -- see classify_e's own
# comment on this verse). This is the opposite shape to every other
# fix involving 惡/恶 in this file: pypinyin's SIMPLIFIED dictionary
# already misreads this one wù on its own, with no help from this file
# needed (apparently matching 好惡/好恶 against the unrelated real noun
# hàowù, "likes and dislikes", rather than parsing it as two separate
# verb-object pairs) -- confirmed directly against real pypinyin output,
# not assumed, since this exact position is easy to get backwards (an
# earlier draft of this very fix did). Traditional already reads this
# position correctly (è) and needs no help. Forced back to è with 遏
# (è, "to restrain/check" -- unambiguous, single-reading, common via
# 遏止/遏制), since simply leaving the character unmodified doesn't help
# when the dictionary's own default for this exact position is already
# wrong.
EWU_SHAN_HAO_WU = "恶善好恶"  # simplified only; see above


def e_force_e_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 惡/恶 that might be the SECOND one in Micah
    3:2's "惡善好惡"/"恶善好恶" (simplified only -- see the comment
    above)."""
    return lang == "zh-hans" and i >= 3 and text[i - 3 : i + 1] == EWU_SHAN_HAO_WU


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


# 只 (zhī, animal/object measure word -- 一隻羊/一只羊 "a sheep", 船隻/船只
# "vessels") vs 只 (zhǐ, "only" -- the default). zh-hant ALREADY writes
# these as two different characters (隻 vs 只), so has zero ambiguity --
# this is a zh-hans-only fix (see process()'s own lang check below).
# Validated against zh-hant's own disambiguation as ground truth across the
# full corpus (not sampled): 1211/1219 correct (99.3%). The 8 misses are
# all "那隻X" (demonstrative 那 + measure word, e.g. "那隻公羊" "that ram")
# -- 那 alone isn't reliable (8 measure vs 1 genuine "只是"-style "only"
# reading right next to it, Psalm 17:14), so left as a safe default miss
# rather than risk a wrong substitution, same philosophy as 為/为's own
# documented accepted gaps.
ZHI_MEASURE_PRECEDING = set("一二三四五六七八九十百千万两几每船")


def classify_zhi(text, i):
    """zh-hans only. i is the index of 只. True for the zhī measure-word
    reading, False to leave it as the default zhǐ "only"."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if before in ZHI_MEASURE_PRECEDING:
        return True
    if after1 == "数":  # 只数 "head count" (Numbers 15:12), not numeral-preceded
        return True
    return False


# 應/应 ("yīng", should/ought/agree/promise -- 應許/应许, 應當/应当, 應允/
# 应允, 應得/应得, the dominant default) vs "yìng" (to respond to/fulfill/
# correspond -- 報應/报应 "retribution", 應驗/应验 "come true" [prophecy],
# 應對/应对 "respond skillfully", 應聲/应声 "respond/echo", 應用/应用 "for
# use"). Two full 20-sample validation rounds on each bucket, 80/80.
YING4_FOLLOWING = set("驗验對对聲声用")
YING4_BAO_PRECEDING = {"zh-hant": "報", "zh-hans": "报"}


def classify_ying(text, i, lang):
    """i is the index of 應/应. True for the yìng reading, False to leave
    it as the default yīng."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if before == YING4_BAO_PRECEDING[lang]:
        return True
    if after1 in YING4_FOLLOWING:
        return True
    return False


# 將/将 (jiàng, noun "a general/commander" -- 將軍/将军, 將帥/将帅, and
# 眾將的/众将的 specifically, distinguished from a false-positive "眾將" by
# the following 的) vs 將/将 (jiāng, "will/about to/shall" -- the
# overwhelmingly dominant default modal auxiliary). Naive guesses (大將/
# 大将, bare 主將/主将) turned out to be 100% false splits on real review --
# e.g. "求主將父顯給我們看" is "ask the Lord [主] to SHOW [將...顯] the
# Father", not "chief general". 將帥/将帅 ("generals/commanders", found
# during a follow-up audit) is unambiguous the same way 將軍/将军 is -- 4
# occurrences (2 Samuel 19:6, Daniel 11:5, 2 Chronicles 32:21, 33:11),
# checked individually, all genuinely the noun.
JIANG_FIXED_COMPOUNDS = {"zh-hant": ["將軍", "將帥", "眾將的"], "zh-hans": ["将军", "将帅", "众将的"]}


def classify_jiang(text, i, lang):
    """i is the index of 將/将. True for "jiàng" (general), False for the
    default "jiāng"."""
    char = "將" if lang == "zh-hant" else "将"
    for compound in JIANG_FIXED_COMPOUNDS[lang]:
        pos = compound.index(char)
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return True
    return False


# 相 (xiàng, "appearance" or "a chancellor/minister" -- 相貌 "appearance",
# 宰相 "chief minister") vs 相 (xiāng, "mutual/each other" -- the dominant
# default, e.g. 相信/相愛/相爱/彼此相/互相). Guessed "面相"/"命相" were both
# false splits on review: the one "面相" match is the idiom 面面相覷 (Jeremiah
# 36:16, "looked at one another"), and the one "命相" match is Genesis
# 44:30's "我父親的命與這童子的命相連" ("bound up with") -- 命 there ends
# the unrelated word "life". Identical in both scripts (相/貌/宰 don't simplify).
XIANG_FIXED_COMPOUNDS = ["相貌", "宰相"]


def classify_xiang(text, i):
    """i is the index of 相. True for "xiàng", False for the default "xiāng"."""
    for compound in XIANG_FIXED_COMPOUNDS:
        pos = compound.index("相")
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return True
    return False


# 省 (xǐng, "to examine/reflect" -- 省察/省悟) vs 省 (shěng, "a
# province"/"to economize" -- the dominant default, e.g. 輕省/轻省
# "light [a burden]", which superficially looks like the same pairing but
# is confirmed genuinely shěng). Identical in both scripts.
SHENG_FIXED_COMPOUNDS = ["省察", "省悟"]


def classify_sheng(text, i):
    """i is the index of 省. True for "xǐng", False for the default "shěng"."""
    for compound in SHENG_FIXED_COMPOUNDS:
        pos = compound.index("省")
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return True
    return False


# 中 (zhòng, "to hit/be struck by" -- 射中/擊中/击中/打中) vs 中 (zhōng,
# "middle/among" -- the overwhelmingly dominant default). Guessed "命中"/
# "中計"/"中计" were both false splits -- "命中" is always 誡命/生命 ending
# in 命 + ordinary zhōng, and the one "中計"/"中计" is "以色列人中計算"
# ("counted AMONG the Israelites"). Only 5 of 4393 are genuine -- a real
# but very low-value fix, kept only because it costs nothing extra in risk.
ZHONG_HIT_PRECEDING = set("射擊击打")


def classify_zhonghit(text, i):
    """i is the index of 中. True for "zhòng" (hit), False for the default
    "zhōng"."""
    before = text[i - 1] if i > 0 else ""
    return before in ZHONG_HIT_PRECEDING


# 還/还 (huán, "to return/repay" -- 歸還/归还, 償還/偿还, 還清/还清, 還債/
# 还债, 交還/交还, the lex-talionis reduplication 以眼還眼/以牙還牙, 還願/
# 还愿) vs 還/还 (hái, "still/yet" -- the dominant default). First draft
# missed 償還/偿还 entirely (caught during round-1 validation and fixed).
HUAN_PRECEDING_VERB = {"zh-hant": set("賠歸交奉復補償"), "zh-hans": set("赔归交奉复补偿")}
HUAN_FOLLOWING_DIRECT = {"zh-hant": set("清債"), "zh-hans": set("清债")}
HUAN_RECIPIENT = set("你他我人主")


def classify_huan(text, i, lang):
    """i is the index of 還/还. True for "huán" (return/repay), False for
    the default "hái"."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if before in HUAN_PRECEDING_VERB[lang]:
        return True
    if after1 in HUAN_FOLLOWING_DIRECT[lang]:
        return True
    if before and after1 and before == after1:
        return True
    if after1 in HUAN_RECIPIENT:
        return True
    wish_char = "願" if lang == "zh-hant" else "愿"
    if wish_char in text[i + 1 : i + 6]:
        return True
    return False


# 結/结 (jiē, "to bear [fruit]" -- 結果子/结果子, 結實/结实 [verified: both
# its "bear fruit" AND "sturdy/solid" senses are jiē], 結子/结子) vs 結/结
# (jié, "to tie/conclude/form" -- the dominant default, e.g. 結束/结束,
# 結合/结合, 結局/结局). Bare "結果"/"结果" (exactly 2 characters) is jié
# ("result") only right after 的; otherwise jiē. First draft missed
# "結好葡萄"/Isaiah 5:2,4 (grapes aren't called 果 in this corpus) --
# fixed by adding corpus-specific crop words, checked in both directions.
JIE_SOLID_CHAR = {"zh-hant": "實", "zh-hans": "实"}
JIE_FRUIT_WORDS = {
    "zh-hant": ["果", "種子", "葡萄", "石榴", "穀實", "五穀", "橄欖", "籽粒"],
    "zh-hans": ["果", "种子", "葡萄", "石榴", "谷实", "五谷", "橄榄", "籽粒"],
}
JIE_BACKWARD_FOLLOWING = set("的了")


def classify_jie(text, i, lang):
    """i is the index of 結/结. True for "jiē" (bear fruit), False for the
    default "jié"."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if after1 == JIE_SOLID_CHAR[lang]:
        return True
    if after1 == "果":
        return before != "的"
    fruit_words = JIE_FRUIT_WORDS[lang]
    if any(w in text[i + 1 : i + 9] for w in fruit_words):
        return True
    if after1 in JIE_BACKWARD_FOLLOWING and any(w in text[max(0, i - 10) : i] for w in fruit_words):
        return True
    return False


# 重 (chóng, "again" -- 重生 "born again" [John 3], 重新/重新, 重複/重复,
# 重建, 重臨/重临) vs 重 (zhòng, "heavy/important" -- the dominant default,
# e.g. 重要, 重擔/重担, 重重 reduplicated "heavily"). Checked what character
# follows every single occurrence (not sampled) -- only these seven ever
# signal chóng here.
CHONG_FOLLOWING = {"zh-hant": set("生新修建造立複臨"), "zh-hans": set("生新修建造立复临")}


def classify_chong(text, i, lang):
    """i is the index of 重. True for "chóng" (again), False for the
    default "zhòng"."""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    return after1 in CHONG_FOLLOWING[lang]


# 喪/丧 (sāng, noun "mourning/funeral" -- 居喪/居丧, 遭喪/遭丧, 弔喪/吊丧,
# 守喪/守丧, 喪家/丧家, 喪事/丧事) vs 喪/丧 (sàng, "to lose" -- the dominant
# default, e.g. 喪膽/丧胆, 喪命/丧命, 喪志/丧志). A following 子 always wins
# first (喪子/丧子 "lose a child" stays sàng even right after 遭, as in
# Isaiah 47:8's "也不遭喪子之事" -- otherwise a bare preceding-遭 check
# would wrongly flag it).
SANG_PRECEDING = {"zh-hant": set("居遭弔守"), "zh-hans": set("居遭吊守")}
SANG_FOLLOWING = set("家事")


def classify_sang(text, i, lang):
    """i is the index of 喪/丧. True for "sāng" (mourning), False for the
    default "sàng"."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if after1 == "子":
        return False
    if before in SANG_PRECEDING[lang]:
        return True
    if after1 in SANG_FOLLOWING:
        return True
    return False


# 當/当 (dàng, "to treat/regard as, fitting, a pawned pledge" -- bare "拿X
# 當Y"/"拿X当Y" without 作 [e.g. "反拿蛇當魚給他", Luke 11:11], 當作/当作
# [guarded: NOT when it's really the modal "當[should]作[do]", e.g. "各人
# 當作的工", Mark 13:34 -- a following 甚麼事/什么事/甚麼呢/什么呢/何用/的
# means it's the modal], 當頭/当头 "a pledge", 妥當/妥当, 穩當/稳当) vs
# 當/当 (dāng, "should/when/to serve as" -- the dominant default). Guessed
# "上當/上当"/"當做/当做" turned out to be false triggers on review.
DANG_TRUE_PRECEDING = {"zh-hant": set("妥穩"), "zh-hans": set("妥稳")}
DANG_FALSE_FOLLOWING = {
    "zh-hant": ["甚麼事", "甚麼呢", "何用", "的"],
    "zh-hans": ["什么事", "什么呢", "何用", "的"],
}
DANG_NA_EXCLUDE_FOLLOWING = set("著着時时年日中作頭头")
DANG_CLAUSE_BREAK = set("。！？；，：、「」『』（）()〈〉\n")


def classify_dang(text, i, lang):
    """i is the index of 當/当. True for "dàng" (treat-as/fitting), False
    for the default "dāng"."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if before in DANG_TRUE_PRECEDING[lang]:
        return True
    if after1 in ("頭", "头"):
        return True
    if after1 == "作":
        after2 = text[i + 2 : i + 5]
        for exc in DANG_FALSE_FOLLOWING[lang]:
            if after2.startswith(exc):
                return False
        return True
    if after1 in DANG_NA_EXCLUDE_FOLLOWING:
        return False
    window_start = max(0, i - 10)
    segment = text[window_start:i]
    na_pos = segment.rfind("拿")
    if na_pos != -1 and not any(ch in DANG_CLAUSE_BREAK for ch in segment[na_pos + 1 :]):
        return True
    return False


# 數/数 (shǔ, "to count" -- 被數/被数 "to be counted" [passive], 所數/所数,
# 數點/数点, 數算/数算, 不可數/不可数, 數過/数过) vs 數/数 (shù, "a number"
# -- the dominant default). Every check below already covers both scripts'
# characters directly (得/地-style, no lang parameter needed).
def classify_shu(text, i):
    """i is the index of 數/数. True for "shǔ" (to count), False for the
    default "shù"."""
    before = text[i - 1] if i > 0 else ""
    before2 = text[i - 2 : i]
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if before in ("被", "所", "勝", "胜"):
        return True
    if after1 in ("點", "点", "算"):
        return True
    if "過" in text[i + 1 : i + 4] or "过" in text[i + 1 : i + 4]:
        return True
    if text[i + 1 : i + 3] in ("的時", "的时"):
        return True
    if text[i + 1 : i + 3] in ("戍樓", "戍楼"):
        return True
    if before in ("記", "记") and after1 != "目":
        return True
    if before2 == "不可":
        return True
    return False


# 率 (shuài, "to lead" -- 率領/率领, bare 率). Exhaustively hand-checked all
# 62 occurrences (small enough to review in full): every single one is
# this military-leadership sense -- "lǜ" (a rate/ratio) never occurs at
# all in this corpus, the opposite direction from the generic-Chinese
# assumption, same shape as 差's own investigation. So this substitutes
# every occurrence unconditionally, like 覺/觉 and unlike every
# minority-flagging classifier above.
def classify_shuai(text, i):
    """i is the index of 率. Always True -- see the comment above for why."""
    return True


# 曾 (zēng, "great-grandparent" -- 曾孫/曾孙, in genealogies) vs 曾 (céng,
# "once/already" -- the dominant default).
ZENG_COMPOUND = {"zh-hant": "曾孫", "zh-hans": "曾孙"}


def classify_zeng(text, i, lang):
    """i is the index of 曾. True for "zēng" (曾孫/曾孙), False for the
    default "céng"."""
    return text[i : i + 2] == ZENG_COMPOUND[lang]


# 強/强 genuinely has three readings in this corpus: qiáng ("strong" -- the
# dominant default, e.g. 強壯/强壮, 剛強/刚强, and also 強盜/强盗 "robber"
# and 強暴/强暴 "violence", both confirmed genuinely qiáng despite looking
# like "forced" compounds), qiǎng ("to force/compel" -- 勉強/勉强, 強逼/强逼,
# 強迫/强迫, 強辯/强辩, 強取/强取, 強奪/强夺, 強留/强留), and jiàng
# ("stubborn" -- 倔強/倔强, 強項/强项 "stiff-necked", 強嘴/强嘴).
QIANG_QIANG3_COMPOUNDS = {
    "zh-hant": ["勉強", "強逼", "強迫", "強辯", "強取", "強奪", "強留"],
    "zh-hans": ["勉强", "强逼", "强迫", "强辩", "强取", "强夺", "强留"],
}
QIANG_JIANG4_COMPOUNDS = {
    "zh-hant": ["倔強", "強項", "強嘴"],
    "zh-hans": ["倔强", "强项", "强嘴"],
}
QIANG_CHAR = {"zh-hant": "強", "zh-hans": "强"}


def classify_qiang(text, i, lang):
    """i is the index of 強/强. Returns 'qiang3' (force/compel), 'jiang4b'
    (stubborn), or None to leave it as the default 'qiáng' (strong)."""
    char = QIANG_CHAR[lang]
    for compound in QIANG_JIANG4_COMPOUNDS[lang]:
        pos = compound.index(char)
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return "jiang4b"
    for compound in QIANG_QIANG3_COMPOUNDS[lang]:
        pos = compound.index(char)
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return "qiang3"
    return None


# 宿 genuinely has three readings here too, all 72 occurrences exhaustively
# hand-checked (small enough to review in full): sù ("to lodge/stay" -- the
# dominant default, e.g. 住宿, 投宿), xiǔ (a numeral + 宿, "a night" --
# 一宿/兩宿/两宿/etc), and xiù ("a constellation" -- 星宿, and 群宿 at
# Isaiah 13:10's "眾星群宿", where 群 rather than 星 directly precedes it).
SU_NUMBERS = set("一二三四五六七八九十百千兩两")


def classify_su(text, i):
    """i is the index of 宿. Returns 'xiu3' (a night), 'xiu4' (a
    constellation), or None to leave it as the default 'sù' (to lodge)."""
    before = text[i - 1] if i > 0 else ""
    if before in SU_NUMBERS:
        return "xiu3"
    if before in ("星", "群"):
        return "xiu4"
    return None


# 都 (dū, "a capital city" -- 京都, 都城) vs 都 (dōu, "all/both" -- the
# overwhelmingly dominant default). Broader guesses (國都/国都, bare 都下,
# 首都) were all false splits on review (e.g. "列國都懼怕他" is "列國/都/
# 懼怕", "all the nations feared him", not "首都" a capital) -- only these
# two narrow bigrams are genuine, with zero exceptions found. Identical in
# both scripts (京/都/城 don't simplify).
DU_WORDS = ("京都", "都城")


def classify_du(text, i):
    """i is the index of 都. True for "dū", False for the default "dōu"."""
    before = text[i - 1] if i > 0 else ""
    return (before + text[i]) in DU_WORDS


# 著 (zhuó/zhù, "notable" or "to write" -- 著名 "famous", 著書 "to write
# books") vs the character's overwhelmingly dominant default, the toneless
# aspect particle "zhe" (看著/看着, 坐著/坐着, etc). Only 7 occurrences of
# 著名/著書 exist in the whole corpus, confirmed by exhaustive search, not
# sampled -- 2 more, "遵著"/"按著" ("in compliance with"/"according to"),
# are false splits where 著 belongs to the PRECEDING verb as the ordinary
# zhe particle instead, guarded below. Scanned as the literal character 著
# in BOTH scripts: zh-hans's own corpus still writes 著名 unconverted (a
# left-over OpenCC drift artifact, the same class of bug as this app's own
# historical 甚么/什么 fix, flagged separately -- not something this
# TTS-only override needs to correct, since the override reads whatever
# character is actually there). 著書/Ecclesiastes 12:12 is the one
# exception that DID convert correctly, to 着书 -- handled as its own
# one-off zh-hans-only check in process() (confirmed, by directly counting
# every "着书" in the whole zh-hans corpus, that there are only two: this
# genuine one, and 2 Kings 22:13's "遵着書上" false positive, the simplified
# counterpart of the zh-hant "遵著" case ZHU_FALSE_POSITIVE_PRECEDING
# already guards below) -- not worth scanning literal 着 everywhere else
# for, since it's the ordinary toneless zhe particle there in nearly every
# other verse in the corpus.
ZHU_WORDS = ("著名", "著書")
ZHU_FALSE_POSITIVE_PRECEDING = set("遵按")


def classify_zhu(text, i):
    """i is the index of 著. True for "zhuó"/"zhù", False for the default
    toneless "zhe"."""
    before = text[i - 1] if i > 0 else ""
    if before in ZHU_FALSE_POSITIVE_PRECEDING:
        return False
    return text[i : i + 2] in ZHU_WORDS


# 和 has two confirmed rare readings in this corpus, both narrow and exact:
# hè ("to join in a response" -- 唱和, "sang antiphonally") and huó ("to
# mix with water/knead" -- 和泥, "mixed clay", including John 9's healing
# account and Exodus 1:14's brick-making). A similar-looking "和詩"/"和歌"
# never actually occurs as a compound -- every candidate is a coincidental
# list-conjunction split ("用琴和/詩歌的聲音", "with the harp AND the sound
# of melody"). By far the rarest fix in the whole file relative to the
# character's own total count (9 genuine out of 12,467), kept only because
# both patterns are exact, zero-false-positive bigrams. Identical in both
# scripts (唱/和/泥 don't simplify).
HE_HE4_WORDS = ("唱和",)
HE_HUO2_WORDS = ("和泥",)


def classify_he(text, i):
    """i is the index of 和. Returns 'he4' or 'huo2' for those two rarer
    readings, or None to leave it as the default "hé"."""
    before = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if (before + text[i]) in HE_HE4_WORDS:
        return "he4"
    if (text[i] + after1) in HE_HUO2_WORDS:
        return "huo2"
    return None


# 種/种 (zhòng, "to sow/plant" -- 耕種/耕种, 栽種/栽种, 種地/种地, 種田/种田,
# 種+在/上/下, bare verb nominalized via a trailing 的, or 種 immediately
# followed by a specific crop/field word) vs 種/种 (zhǒng, noun "a kind" or
# "seed" -- the dominant default, e.g. 各種/各种, 種子/种子, and critically
# 撒種/撒种 "to sow SEED" and 播種/播种, where 種/种 is the noun object of
# 撒/播, exactly like the standard dictionary word 播種/bōzhǒng, regardless
# of what follows -- a trailing 在-phrase or 的 belongs to the larger
# clause, not to 種/种 itself, confirmed by real cases like "撒好種在田裡"
# (Matthew 13:24) and "餘種在世上" (Genesis 45:7), where 好/餘/余 are a noun
# modifier forming a noun phrase with 種/种 first).
ZHONG_SOW_COMPOUNDS = {
    "zh-hant": ["耕種", "栽種", "種地", "種田"],
    "zh-hans": ["耕种", "栽种", "种地", "种田"],
}
ZHONG_SOW_NOUN_GUARD = {"zh-hant": set("好義穀餘撒播"), "zh-hans": set("好义谷余撒播")}
ZHONG_SOW_FIELD_OBJECTS = {
    "zh-hant": ["葡萄園", "葡萄之處", "一千", "毒害", "小茴香", "大茴香", "小麥", "大麥", "粗麥", "田地", "你的地"],
    "zh-hans": ["葡萄园", "葡萄之处", "一千", "毒害", "小茴香", "大茴香", "小麦", "大麦", "粗麦", "田地", "你的地"],
}
ZHONG_SOW_CHAR = {"zh-hant": "種", "zh-hans": "种"}


def classify_zhongsow(text, i, lang):
    """i is the index of 種/种. True for "zhòng" (sow/plant), False for the
    default "zhǒng" (kind/seed)."""
    char = ZHONG_SOW_CHAR[lang]
    before1 = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    for compound in ZHONG_SOW_COMPOUNDS[lang]:
        pos = compound.index(char)
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return True
    if before1 in ZHONG_SOW_NOUN_GUARD[lang]:
        return False
    if before1 == char and after1 == "的":
        return False
    if after1 in ("在", "上", "下"):
        return True
    if after1 == "的":
        return True
    for obj in ZHONG_SOW_FIELD_OBJECTS[lang]:
        if text[i + 1 : i + 1 + len(obj)] == obj:
            return True
    if text[max(0, i - 2) : i + 1] == f"也不{char}":
        return True
    if text[max(0, i - 3) : i + 1] == f"不耕不{char}":
        return True
    return False


# 教 (jiāo, "to teach someone directly" -- a bare, uncompounded 教
# immediately taking a direct personal/body-part object, nothing else
# attached to it) vs 教 (jiào, "religion/teaching/doctrine" -- the
# overwhelmingly dominant default: 教會/教会 "church", 異教/异教, 教訓/教训,
# 教導/教导, 管教, 受教, and many more fixed compounds that stay jiào
# regardless of their own noun/verb role). Only 3 of 492 occurrences are
# genuine bare jiāo, found by exhaustively reviewing every occurrence not
# already matching an established jiào compound.
JIAO1_FIXED = {
    "zh-hant": ["教他們迦勒底", "教舌頭", "教我百姓"],
    "zh-hans": ["教他们迦勒底", "教舌头", "教我百姓"],
}


def classify_jiao1(text, i, lang):
    """i is the index of 教. True for "jiāo" (teach directly), False for
    the default "jiào"."""
    return any(text[i : i + len(pat)] == pat for pat in JIAO1_FIXED[lang])


# 空 (kòng, "vacant/free space" -- 空地 "a plot of open/vacant ground"
# and 空閒/空闲 "vacant, unoccupied" [of a place standing empty; none of
# this corpus's 3 occurrences use the other common sense, "free time",
# but both senses of the dictionary word 空閒/空闲 keep the same kòng
# reading regardless]) vs 空 (kōng, "empty/hollow/sky/in vain" -- the
# overwhelmingly dominant default: 虛空/虚空 "vanity" [saturating
# Ecclesiastes], 空中 "in the sky/air", 空氣/空气, 空手, 空的/空地's own
# sibling senses, and many more). Only 13 of 230 occurrences are the
# kòng compounds, once the reduplicated adverb 空空地/空空的 ("kōngkōng
# de", empty-handedly -- Ruth 1:21, 1 Samuel 6:3) is guarded against:
# its trailing "空地" is not the word 空地 at all, just the second 空
# (kōng) followed by the toneless adverbial "de" particle that 地's own
# classify_di already handles elsewhere in this file.
#
# pypinyin's own phrase-level tagger is a useful but
# incomplete signal here: it correctly tags 空地 (all 10) and one of
# 空閒/空闲's 3 occurrences (Genesis 32:16) as kòng, but wrongly tags the
# other 2 (Isaiah 6:11, Matthew 12:44) kōng even though the dictionary
# word 空閒/空闲 keeps kòng for both its "vacant place" and "free time"
# senses -- confirming the fixed compound, not per-instance context, is
# the right unit to match.
KONG_QIAN_COMPOUNDS = {
    "zh-hant": ["空地", "空閒"],
    "zh-hans": ["空地", "空闲"],
}


def classify_kong(text, i, lang):
    """i is the index of 空. True for "kòng" (vacant/free space), False
    for the default "kōng" (empty/hollow/sky/in vain)."""
    if i > 0 and text[i - 1] == "空":
        return False  # 空空地/空空的 -- see this function's own comment
    return any(text[i : i + len(c)] == c for c in KONG_QIAN_COMPOUNDS[lang])


# 磨 (mò, noun "a mill" -- 推磨 "to turn/operate a millstone by hand" and
# 磨子 "a mill", both fixed dictionary words that keep mò regardless of
# the surrounding sentence) vs 磨 (mó, verb "to grind/rub/sharpen/wear
# down/torment" -- the dominant default: 折磨, 磨難/磨难, 磨煉/磨练, 磨快,
# 磨得, 消磨, 纏磨/缠磨, 磨麵/磨面, and many more). Only 9 of 59
# occurrences are 推磨/磨子. Left alone on purpose: 磨石/上磨石/下磨石
# ("a millstone" as the physical object thrown, hung around a neck, or
# pledged) is, despite the English gloss, a different dictionary word
# from 石磨 and pypinyin itself tags it mó, not mò; and the one
# "用磨推...或用臼搗" parallel (Numbers 11:8, "ground in a mill, or beaten
# in a mortar", where 磨 plays the same noun role as 臼) is the sole
# counter-signal for extending the fix there, which isn't enough on its
# own given pypinyin's own disagreement -- so both are left at the
# default rather than forced either way.
MO_MILL_COMPOUNDS = ["推磨", "磨子"]


# A later follow-up found this comment's own "磨麵/磨面... many more" claim
# wasn't quite right: 3 of this corpus's 4 磨麵/磨面 occurrences (Ezekiel
# 44:30, Numbers 15:20, 15:21 -- "grind wheat into flour", genuinely mó,
# the verb) default correctly in TRADITIONAL but wrongly to mò in
# SIMPLIFIED; the fourth (Isaiah 47:2's "用磨磨麵/用磨磨面", "take the
# millstones and grind meal") already reads mó correctly in both. zh-hans
# only. Substituted with 魔 (mó, unambiguous, single-reading, common via
# 魔鬼 "devil/demon").
def mo2_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 磨 that might be immediately followed by 麵/面
    (zh-hans only -- see the comment above)."""
    return lang == "zh-hans" and i + 1 < len(text) and text[i + 1] == "面"


def classify_mo(text, i):
    """i is the index of 磨. True for "mò" (a mill, noun), False for the
    default "mó" (to grind, verb)."""
    for compound in MO_MILL_COMPOUNDS:
        pos = compound.index("磨")
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return True
    return False


# 冠 was investigated in the same follow-up sweep as 空/磨 above and
# deliberately left alone -- no classify_guan function exists. The only
# candidate alternate reading, "guàn" (verb, to crown/place first, as in
# 冠軍/冠军 "champion" or 冠禮/冠礼 "capping rite"), never once occurs in
# this corpus: all 87 occurrences are 冠冕 ("crown", noun) or a bare 冠
# in the same noun sense (華冠/华冠, 聖冠/圣冠, 戴冠), always "guān".
#
# 給/给 and 傳/传 were both investigated in the same broad sweep as the
# twenty-one characters above and deliberately left alone -- no
# classify_gei/classify_chuan function exists.
#
# 給/给: the only candidate alternate reading, "jǐ" in 供給/供给 ("to
# supply"), turned out to be a genuinely disputed pronunciation in modern
# Mandarin rather than a dictionary-unambiguous error -- unlike every other
# character in this file, plain pypinyin itself reads 供給 as "gōnggěi",
# not "jǐ", on real verses from this corpus. Every other fix here was
# built because pypinyin and the dominant default both got something
# wrong in the same direction; this one doesn't clear that bar.
#
# 傳/传: the only candidate ("列傳/列传", at 2 Samuel 4:4) turned out to be
# a coincidental split on direct inspection -- "從耶斯列/傳到" ("news...
# from Jezreel/spread"), not the word "列傳" at all. Zero genuine zhuàn
# occurrences exist in this corpus. (A book title like 使徒行傳/使徒行传,
# "Acts", was the original hypothesis for where zhuàn might appear, but
# confirmed to never occur in the verse text this script processes at
# all -- book titles are rendered from a separate data table elsewhere in
# the app, not embedded per-verse.)


# 參/参 (cān, "to participate/accuse", Samson's/Sanballat's name
# component, etc. -- the dominant default, confirmed correct by
# pypinyin) vs 參/参 (shēn, "Orion", the constellation name 參星, 3 of 90
# occurrences).
CAN_CHAR = {"zh-hant": "參", "zh-hans": "参"}


def classify_can(text, i, lang):
    """i is the index of 參/参. True for the "shēn" reading (參星, Orion),
    False for the default "cān"."""
    return text[i : i + 2] == CAN_CHAR[lang] + "星"


# 奔 (bēn, "to run/rush" -- the dominant default) vs 奔 (bèn, "to seek
# refuge with", only in 投奔, 9 of 73 occurrences). Unlike every other
# character in this file, pypinyin already gets both readings right here
# -- kept anyway since the fix is a zero-risk, zero-false-positive
# literal match, the same "costs nothing extra" logic as 中's own
# tiny-count fix.
def classify_ben(text, i):
    """i is the index of 奔. True for the "bèn" reading (投奔), False for
    the default "bēn"."""
    return text[i - 1 : i + 1] == "投奔"


# 塞 (sāi, "to stuff/block" -- the dominant default) vs 塞 (sài, a proper
# noun -- 塞特/Seth, 塞浦路斯/Cyprus, 蘭塞/兰塞 Rameses, and zh-hans's own
# 埃塞俄比亞 Ethiopia) vs 塞 (sè, 閉塞/堵塞 "blocked up"). zh-hant/zh-hans
# raw counts differ by 2 (51 vs 53) for a genuine reason, not a bug: Acts
# 8:27's "Ethiopia" is transliterated differently between editions --
# zh-hant's "衣索匹亞" (no 塞 at all) vs zh-hans's "埃塞俄比亞" (two 塞).
SAI4_WORDS = {
    "zh-hant": ["塞特", "塞浦路斯", "蘭塞"],
    "zh-hans": ["塞特", "塞浦路斯", "兰塞", "埃塞俄比亚"],
}
SE4_WORDS = {"zh-hant": ["閉塞", "堵塞"], "zh-hans": ["闭塞", "堵塞"]}


def classify_sai(text, i, lang):
    """i is the index of 塞. Returns "sai4" (a proper noun), "se4"
    (閉塞/堵塞, blocked up), or None for the default "sāi" (bare verb, to
    stuff/block)."""
    for w in SAI4_WORDS[lang]:
        pos = w.index("塞")
        start = i - pos
        if start >= 0 and text[start : start + len(w)] == w:
            return "sai4"
    for w in SE4_WORDS[lang]:
        pos = w.index("塞")
        start = i - pos
        if start >= 0 and text[start : start + len(w)] == w:
            return "se4"
    return None


# 倒 (dǎo, "fall/topple/collapse") vs 倒 (dào, "pour/invert" plus the
# adverb "instead/on the contrary") -- a near-50/50 split (319/290 of 609
# occurrences) with nothing left unclassified: every occurrence resolves
# to one reading or the other below, so this is safe to integrate
# regardless of which reading a TTS engine might otherwise default to.
DAO_FALL_PRECEDING = set("跌仆推撞打摔伐絆绊觸触顛颠蹶跐翻壓压坍砍駁驳")
DAO_FALL_FOLLOWING = set("塌斃毙臥卧嚼噍")
DAO_FALL_LOCATIVES = [
    "刀下", "刀劍", "刀剑", "田野", "田間", "田间",
    "曠野", "旷野", "腳下", "脚下", "面前",
]
DAO_WRATH_PRECEDING = "忿怒烈怒惱恨怒氣恼恨怒气"
QING_DAO_POUR_WHITELIST = [
    "傾倒天上的瓶", "忿怒如火傾倒", "將命傾倒",
    "将命倾倒", "倾倒天上的瓶", "忿怒如火倾倒",
]


def classify_dao(text, i):
    """i is the index of 倒. Returns "dao3" (fall/topple) or "dao4"
    (pour/invert/"instead") -- always one or the other, never left
    unclassified."""
    before1 = text[i - 1] if i >= 1 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if before1 == "反":
        return "dao4"  # 反倒 = "on the contrary", always dao4
    if before1 in ("傾", "倾"):
        ctx = text[max(0, i - 15) : i + 15]
        if any(w in ctx for w in QING_DAO_POUR_WHITELIST):
            return "dao4"
        return "dao4" if after1 == "在" else "dao3"
    if before1 in DAO_FALL_PRECEDING:
        return "dao3"
    if after1 in DAO_FALL_FOLLOWING:
        return "dao3"
    if after1 in ("在", "於", "于"):
        loc = text[i + 2 : i + 8]
        if any(l in loc for l in DAO_FALL_LOCATIVES):
            return "dao3"
        if "身上" in loc[:3]:
            before8 = text[max(0, i - 9) : i]
            return "dao4" if any(w in before8 for w in DAO_WRATH_PRECEDING) else "dao3"
    return "dao4"


# 撒 -- well over 2000 of 2440 occurrences are not the verb at all, but a
# syllable inside proper nouns (耶路撒冷 Jerusalem, 撒母耳 Samuel, 撒瑪利亞/
# 撒玛利亚 Samaria, 拿撒勒 Nazareth, 以撒 Isaac, 撒拉 Sarah, 該撒/该撒
# Caesar, 撒該/撒该 Zacchaeus, 撒但/撒旦 Satan, and more), and multiple
# independent dictionaries (zdic.net's 國語辭典 entries for 耶路撒冷 and for
# 撒網/撒网, and the MOE's own 重編國語辭典) confirm these are all read
# "sā" -- the same reading as the colloquial verb senses 撒謊/撒谎 "lie",
# 撒歡/撒欢 "frolic", and, counter to a first guess since this word carries
# the strongest "scatter" intuition of the group, 撒網/撒网 "cast a net"
# too. The genuine "sǎ" minority is narrower than that intuition
# suggests: only the "scatter granular/powdered matter" sense the MOE
# dictionary itself illustrates with 撒種、撒胡椒粉、撒傳單 -- which in this
# corpus is just 撒種/撒种 "to sow" (33x) and 撒鹽/撒盐 "to sprinkle salt"
# (2x), plus the bare "撒的時候/撒的时候" continuing the same sowing
# parable within Matthew 13/Mark 4 (3x).
SA3_WORDS = {
    "zh-hant": ["撒種", "撒鹽", "撒的時候"],
    "zh-hans": ["撒种", "撒盐", "撒的时候"],
}


def classify_sa(text, i, lang):
    """i is the index of 撒. True for the "sǎ" reading (scattering
    granular matter: 撒種/撒种 to sow, 撒鹽/撒盐 to sprinkle salt), False
    for the default "sā" (every proper noun built on this syllable, plus
    撒謊/撒谎, 撒歡/撒欢, and 撒網/撒网)."""
    return any(text[i : i + len(w)] == w for w in SA3_WORDS[lang])


# 禁 (jìn, "forbid" -- the dominant default) vs 禁 (jīn, "endure/bear",
# only in the fixed idiom 情不自禁, 2 occurrences).
JIN1_WORDS = ("情不自禁",)


def classify_jin(text, i):
    """i is the index of 禁, the last character of 情不自禁. True for the
    "jīn" reading, False for the default "jìn"."""
    return any(text[i - len(w) + 1 : i + 1] == w for w in JIN1_WORDS)


# 解 (jiě, "untie/explain" -- the dominant default) vs 解 (jiè, "to
# escort a prisoner", a fixed set of "escort to X" phrasings, 15
# occurrences).
JIE4_FIXED = {
    "zh-hant": ("解到", "解去", "解送", "解在羅馬", "解他到", "解這人到"),
    "zh-hans": ("解到", "解去", "解送", "解在罗马", "解他到", "解这人到"),
}


def classify_jie4(text, i, lang):
    """i is the index of 解. True for the "jiè" reading (escorting a
    prisoner), False for the default "jiě"."""
    return any(text[i : i + len(w)] == w for w in JIE4_FIXED[lang])


# 便 (biàn, "then/convenient" -- the dominant default) vs 便 (pián,
# "cheap/advantage", only in 便宜, 4 occurrences).
BIAN_PIAN2_WORDS = ("便宜",)


def classify_bian(text, i):
    """i is the index of 便. True for the "pián" reading (便宜), False for
    the default "biàn"."""
    return any(text[i : i + len(w)] == w for w in BIAN_PIAN2_WORDS)


# 扎 -- zh-hans only, mirroring 只's own precedent exactly: zh-hant keeps
# this fully unambiguous via a separate character, 紮 (zā, "to bind"),
# distinct from 扎 (zhā, "to prick/take root/make camp"). zh-hans merges
# both senses into one glyph, 扎, where only 2 of 21 occurrences are the
# zā ("bind") sense.
ZA1_WORDS = ("扎成筏子", "扎上盖的")


def classify_za(text, i):
    """i is the index of 扎 (zh-hans only). True for the "zā" reading (to
    bind), False for the default "zhā"."""
    return any(text[i : i + len(w)] == w for w in ZA1_WORDS)


# 嚼 (jué, "to chew" -- the dominant default) vs 嚼 (jiào, only in the
# fixed dietary-law term 倒嚼 "to chew the cud", 11 of 24 occurrences).
# 嚼環/嚼环 ("bit", as in a horse's bit) is left alone -- its standard
# reading is genuinely unsettled on inspection, the same bar 給/给 didn't
# clear.
JIAO4B_WORDS = ("倒嚼",)


def classify_jiao4b(text, i):
    """i is the index of 嚼, the last character of 倒嚼. True for the
    "jiào" reading (to chew the cud), False for the default "jué"."""
    return any(text[i - len(w) + 1 : i + 1] == w for w in JIAO4B_WORDS)


# 哄 -- zh-hans only, the same OpenCC-drift shape as 著書->着书 and 扎:
# zh-hant keeps this unambiguous via a separate character, 鬨 (hòng,
# "clamor/uproar"), at all 8 locations where zh-hans instead merges it
# into 哄嚷. zh-hant's own 哄 only ever means hǒng ("deceive") there.
HONG4_WORDS = ("哄嚷",)


def classify_hong(text, i):
    """i is the index of 哄 (zh-hans only). True for the "hòng" reading
    (哄嚷, clamor), False for the default "hǒng"."""
    return any(text[i : i + len(w)] == w for w in HONG4_WORDS)


# 斗 -- zh-hans only, the same merge shape as 只/扎/哄: zh-hant keeps this
# unambiguous via a separate character, 鬥 (dòu, "to fight", 戰鬥/爭鬥/鬥毆/
# 鬥拳/相鬥, 17 occurrences), distinct from 斗 (dǒu, "a dry-measure unit /
# the Big Dipper", 20 occurrences). zh-hans merges both into 斗 (37 total,
# confirmed exactly 17+20 by direct count). Validated exhaustively: every
# one of zh-hans's 37 occurrences falls into one of the five fixed dòu
# compounds below or the dǒu default, with none left over.
DOU4_FOLLOWING = ("斗拳", "斗殴")  # 斗 is the first character
DOU4_PRECEDING = ("战斗", "争斗", "相斗")  # 斗 is the second character


def classify_dou(text, i):
    """i is the index of 斗 (zh-hans only). True for the "dòu" reading (to
    fight), False for the default "dǒu"."""
    if text[i : i + 2] in DOU4_FOLLOWING:
        return True
    return text[i - 1 : i + 1] in DOU4_PRECEDING


# 占 -- zh-hans only, the same merge shape as 斗 above: zh-hant keeps this
# unambiguous via a separate character, 佔 (zhàn, "to occupy", 30
# occurrences -- 佔據/侵佔/霸佔/佔了+placename/佔...的便宜, and more),
# distinct from 占 (zhān, "to divine", always and only 占卜, 26
# occurrences, confirmed by direct count to be zh-hant's sole pattern for
# this character). zh-hans merges both into 占 (56 total, confirmed
# exactly 26+30). Since 占卜 is exhaustively confirmed as the only zhān
# pattern, the classifier is simpler and safer as a complement rule
# (force zhàn everywhere else) than a literal list of 佔's many
# compounds, the same "force the dominant" shape as 差/率.
def classify_zhan(text, i):
    """i is the index of 占 (zh-hans only). True for the "zhàn" reading
    (to occupy), False for the "zhān" reading (占卜, to divine) --
    forcing the former since it's the one with many compounds, trusting
    the latter's single fixed compound to already default correctly."""
    return text[i : i + 2] != "占卜"


# 脏 -- zh-hans only, the same merge shape as 斗 and 占 above: zh-hant
# keeps this unambiguous via two separate characters, 臟 (zàng, "internal
# organs", 五臟/臟腑/蓋臟的脂油, 21 occurrences) and 髒 (zāng, "dirty",
# 骯髒/髒物, 3 occurrences). zh-hans merges both into 脏 (24 total,
# confirmed exactly 21+3).
ZANG1_FOLLOWING = ("脏物",)  # 脏 is the first character
ZANG1_PRECEDING = ("肮脏",)  # 脏 is the second character


def classify_zang(text, i):
    """i is the index of 脏 (zh-hans only). True for the "zāng" reading
    (dirty), False for the default "zàng" (internal organs)."""
    if text[i : i + 2] in ZANG1_FOLLOWING:
        return True
    return text[i - 1 : i + 1] in ZANG1_PRECEDING


# 擔/担 (dān, "to carry/bear/undertake", verb -- the dominant default:
# 擔當/担当, 擔憂/担忧, 擔負/担负, 擔罪/担罪, 承擔/承担, and bare transitive
# uses like 擔他們主的工作) vs 擔/担 (dàn, "a burden/load", noun -- only
# 重擔/重担 and 擔子/担子, 35 of 140 occurrences). No lang parameter needed:
# the context checks (重 before, 子 after) are identical in both scripts
# even though the trigger character itself differs.
def classify_dan(text, i):
    """i is the index of 擔/担. True for the "dàn" noun reading (重擔/重担,
    擔子/担子), False for the default "dān" verb reading."""
    if i > 0 and text[i - 1] == "重":
        return True
    return i + 1 < len(text) and text[i + 1] == "子"


# 盛 (chéng, "to hold/contain/serve [a substance]", verb -- 盛水/盛酒/盛油/
# 盛滿/盛满/盛在/盛上, the minority) vs 盛 (shèng, "flourishing/abundant",
# adjective -- the dominant default: 強盛/强盛, 豐盛/丰盛, 茂盛, 昌盛, 興盛/
# 兴盛, 繁盛, 盛筵/盛宴 "a sumptuous feast", 盛行 "to be rampant" [dictionary
# shèngxíng, not chéngxíng]). Three standalone adjective idioms where 盛 is
# the clause-final predicate, not leading a 2-char compound, are guarded
# separately: 何其盛 (Daniel 4:3, Zechariah 9:17), 日增月盛 (Genesis 26:13),
# and 極豐極盛/极丰极盛 (Genesis 41:47).
SHENG4_ADJ_COMPOUNDS = {
    "zh-hant": ["強盛", "豐盛", "茂盛", "昌盛", "興盛", "繁盛", "盛筵", "盛宴", "盛行"],
    "zh-hans": ["强盛", "丰盛", "茂盛", "昌盛", "兴盛", "繁盛", "盛筵", "盛宴", "盛行"],
}
SHENG4_IDIOM_TRAILING = {
    "zh-hant": ["何其盛", "日增月盛", "極豐極盛"],
    "zh-hans": ["何其盛", "日增月盛", "极丰极盛"],
}


def classify_sheng_cheng(text, i, lang):
    """i is the index of 盛. True for "chéng" (to hold/contain/serve,
    verb), False to leave it as the default "shèng" (flourishing/
    abundant, adjective)."""
    for compound in SHENG4_ADJ_COMPOUNDS[lang]:
        pos = compound.index("盛")
        start = i - pos
        if start >= 0 and text[start : start + len(compound)] == compound:
            return False
    for idiom in SHENG4_IDIOM_TRAILING[lang]:
        start = i - len(idiom) + 1
        if start >= 0 and text[start : i + 1] == idiom:
            return False
    return True


# 圈 (juàn, noun "a pen/fold for livestock" -- 羊圈 "sheepfold" [confirmed
# juàn, not quān, by standard Mandarin dictionaries, distinct from the
# "circle/ring" quān below], 馬圈/马圈, 牲畜...圈, 群畜的圈, and bare
# references back to a flock's fold such as 本圈/你圈/他們的圈) vs 圈 (quān,
# the dominant default -- a literal circle/ring/band: 鐵圈/铁圈, 銅圈/铜圈,
# 月牙圈, 圓圈/圆圈, 花圈, 地球大圈; the fixed idiom 圈套 "a trap/snare"; and
# every verb sense, including "to fence/hedge around" [圈上籬笆/圈上篱笆, cf.
# 圈地 "land enclosure", always quān] and "to catch in a net" [圈住]). 立 is
# a real false-positive risk, preceding 圈 in both a genuine juàn compound
# (立圈, "erect pens", 2 Chronicles 32:28) and a quān one (設立圈套/设立圈套,
# "set a trap", Jeremiah 5:26) -- resolved by checking the 圈套 guard
# unconditionally first. Habakkuk 3:17's "圈中絕了羊/圈中绝了羊" has no
# preceding lexical trigger at all (clause-initial); caught instead by its
# own following character. A genuine-looking third reading, "juān" (to
# confine/imprison, e.g. 把雞圈起來/把鸡圈起来), was investigated for three
# metaphorical "圈在/圈到...裡/中" verses (Galatians 3:22,23; Romans 11:32,
# "shut up under sin/disobedience/the law") and declined, the same bar
# 給/给 and 傳/传 didn't clear -- left at the default quān.
QUAN_JUAN4_PRECEDING = {
    "zh-hant": set("羊馬如像立壘本你的之這"),
    "zh-hans": set("羊马如像立垒本你的之这"),
}


def classify_quan(text, i, lang):
    """i is the index of 圈. True for "juàn" (a pen/fold for livestock),
    False to leave it as the default "quān" (circle/ring, or the 圈套 trap
    idiom)."""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if after1 == "套":
        return False
    if after1 == "中":
        return True  # Habakkuk 3:17's bare "圈中絕了羊/圈中绝了羊"
    before1 = text[i - 1] if i > 0 else ""
    return before1 in QUAN_JUAN4_PRECEDING[lang]


# 縫/缝 (féng, verb "to sew" -- 縫補/缝补, 縫嚴/缝严, 縫麻布/缝麻布, 縫在/缝在,
# 縫靠枕/缝靠枕, and 補縫/补缝 "to caulk" [Ezekiel 27:9,27 -- the same
# verb-verb compound as 縫補/缝补 in reversed order]) vs 縫/缝 (fèng, noun
# "a seam/crack/gap" -- 出氣之縫/出气之缝, 縫兒/缝儿 [the seamless robe, John
# 19:23], 骨縫/骨缝, 甲縫/甲缝, 離縫/离缝, 錯縫/错缝). An exhaustive, even 8/8
# split with nothing left unclassified -- like 倒's own classifier
# elsewhere in this file, always resolves to one reading or the other.
FENG2_FOLLOWING = {"zh-hant": set("補嚴麻在靠"), "zh-hans": set("补严麻在靠")}
FENG2_PRECEDING = {"zh-hant": "補", "zh-hans": "补"}


def classify_feng(text, i, lang):
    """i is the index of 縫/缝. Returns "feng2" (to sew, verb) or "feng4"
    (a seam/crack, noun) -- always one or the other, never left
    unclassified."""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if after1 in FENG2_FOLLOWING[lang]:
        return "feng2"
    before1 = text[i - 1] if i > 0 else ""
    if before1 == FENG2_PRECEDING[lang]:
        return "feng2"
    return "feng4"


# 興/兴 ("xìng", mood/happy -- 高興/高兴 "happy", the ONLY genuine xìng word
# found in this corpus, confirmed by an exhaustive full-corpus search for
# every other real xìng vocabulary item [興趣/興致/雅興/助興/掃興/即興/興頭/
# 興味/乘興/盡興, zero found]) vs "xīng", to rise/flourish/begin/prosper,
# the overwhelmingly dominant default: 興起/興旺/復興/興盛/振興/奮興/興兵/
# 興工/興家立業, and many more. 11 of 174 occurrences are genuine xìng (all
# 高興/高兴). Identical in both scripts -- no lang parameter needed, the
# check is on the preceding character 高 alone, which doesn't simplify.
def classify_xing_mood(text, i):
    """i is the index of 興/兴. True for the "xìng" reading (高興/高兴,
    happy/pleased), False for the default "xīng" (rise/flourish/begin)."""
    return i > 0 and text[i - 1] == "高"


# 量 genuinely splits close to evenly in this corpus between liàng (noun,
# "amount/capacity/quantity" -- 力量/膽量/胆量/身量/分量/飯量/饭量/限量/無量/
# 无量, plus three lexicalized exceptions that read liàng despite looking
# verb-like: 較量/较量, 酌量 [to contend/exercise discretion] and 量力[而行]
# [according to one's ability], plus two one-off literary noun uses, 其量/
# 之量 ["the measure of...", Job 11:9, Jeremiah 51:13]) and liáng (verb "to
# measure" -- 商量/思量/衡量/丈量/審量/审量/度量/測量/测量 [lexicalized
# "V+liang" compounds], 量器/量度/量帶/量带 [verb-attributive "a device for
# measuring"], and the fully productive "量+object" construction that
# saturates Ezekiel 40-47's temple-measuring vision and Revelation 11/21's
# city-measuring -- 量地/量牆/量门/量殿/量院/量祭壇/量那城/量城牆/量那門/
# 量衛房/量內院/量外院/量四面/量四圍/量諸水/量蒼天/量上天/東量/南量/西量/北量/
# 量一量/量了X肘/量起/量到/量給/量出, and more). Like 倒, genuinely
# bidirectional with nothing left to a default: 136 of 263 are liàng, 127
# are liáng -- both substituted unconditionally. Identical in both
# scripts, but this classifier takes no lang parameter (same as
# classify_e), so every preceding-character set below holds both scripts'
# forms directly.
LIANG4_NOUN_PRECEDING = set("力膽胆身分飯饭限無无")
LIANG4_EXCEPTION_PRECEDING = set("較较酌")  # 較量/较量, 酌量
LIANG4_ONEOFF = ("其量", "之量")  # Job 11:9, Jeremiah 51:13


def classify_liang(text, i):
    """i is the index of 量. Returns "liang4" (amount/capacity, noun) or
    "liang2" (to measure, verb) -- always one or the other, never left
    unclassified."""
    before1 = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if before1 in LIANG4_NOUN_PRECEDING or before1 in LIANG4_EXCEPTION_PRECEDING:
        return "liang4"
    if after1 == "力":
        return "liang4"  # 量力(而行)/量力捐, Ezra 2:69 -- lexicalized liang4
    if text[i - 1 : i + 1] in LIANG4_ONEOFF:
        return "liang4"
    return "liang2"


# 儹 (zǎn, "to accumulate/save up") -- identical in both scripts (this
# archaic Union-Version character has no separate simplified form), always
# in the fixed phrase 積儹/积儹 "to lay up [treasure]" (Matthew 6:19,20;
# James 5:3, 3 occurrences). pypinyin itself already resolves bare 儹 to
# "zan3" correctly, unlike every other character in this file -- but a
# reader directly reported it mispronounced by this app's real TTS voices
# regardless, which is plausible for a character this rare (effectively
# absent from modern written Chinese outside this one 19th-century
# translation choice) even though it happens to be in pypinyin's own
# dictionary. Substituted unconditionally with 攢/攒, the modern standard
# character for the same word and reading (積攢/积攒, 攢錢/攒钱 "to save
# money" are both everyday vocabulary any TTS voice should know).
def classify_zan(text, i):
    """i is the index of 儹. Always True -- substituted unconditionally,
    like 率."""
    return True


# 難/难 (nán, "difficult/hard" -- 困難/困难, 難過/难过, 難道/难道, 難以/难以,
# 難題/难题, 難免/难免, 難怪/难怪, 難處/难处 "a difficulty" [NOT 長處/长处
# "merit", a different character handled by classify_chang above] -- vs
# nàn, "disaster/calamity/suffering/to blame" -- 災難/灾难, 患難/患难,
# 苦難/苦难, 難民/难民, 遇難/遇难, 責難/责难, 急難/急难, 大難/大难).
# Genuinely bidirectional in this corpus, the same shape as 倒/縫/缝/量:
# 487 total occurrences, exhaustively hand-reviewed (not sampled, given
# the volume), every single one resolved to one reading or the other --
# plus a third bucket, proper nouns built on this syllable (哈難/哈难
# "Hanan", 約哈難/约哈难 "Johanan", 伊勒哈難/伊勒哈难 "Elhanan", 亞珥難/
# 亚珥难 "Arnan", 亞難/亚难 "Ananiah", 亞難尼/亚难尼, 亞難雅/亚难雅, 哈薩
# 以難/哈萨以难 "Hazar-enan"), which read nán by convention, confirmed by
# pypinyin defaulting every one of them to nan2. 256 are nàn, 172 are
# nán, 59 are proper-noun -- nothing left to a safe default, unlike every
# minority-flagging classifier above.
#
# A reader flagged 急難/急难 specifically (Psalm 22:11, "急難臨近了"),
# expecting nàn; confirmed as a real bug by testing plain pypinyin against
# all 32 real 急難/急难 occurrences in this corpus -- it got 100% of them
# wrong, always defaulting to nán, the same failure shape documented
# throughout this file.
#
# Five genuine coincidental-split false positives were found and fixed by
# checking trailing (X難) compounds BEFORE leading (難X) compounds: 苦難|
# 擔憂 (Amos 6:6) would otherwise wrongly split as 苦+難擔; 苦難|得以
# (Hebrews 2:10) as 苦+難得; 急難|為何 (Judges 11:7) as 急+難為; 那災難|
# 以後 (Mark 13:24) as 那災+難以; 苦難|成了 (Psalm 78:49) as 苦+難成 -- all
# five found by an exhaustive full-corpus search for every leading/trailing
# compound pair that can coincide on the same 難/难, not guessed at. A
# sixth, 約哈難|說 (Jeremiah 40:16, "Johanan said") would coincidentally
# also match the leading compound 難說, but since proper nouns are checked
# first and both resolve to nán anyway, it's harmless either way --
# 難說 has zero genuine (non-proper-noun) occurrences in this corpus.
#
# 難道/难道 (53 occurrences, the rhetorical "could it be that...") and
# 難得/难得 (2 occurrences, "rare/hard to get") are both confirmed safe:
# every 難道/难道 is genuine, and 難得/难得's only non-genuine candidate is
# the Hebrews 2:10 collision above, already resolved by the
# trailing-before-leading check order.
#
# IMPORTANT CAVEAT, unique to this character: no safe single-character
# homophone substitute exists in standard Mandarin for nàn (256 of 487
# occurrences -- the majority, and the exact direction Psalm 22:11 needs).
# An exhaustive search of pypinyin's own dictionary for single-reading-only
# nan4 characters found exactly two real candidates: 婻 (used in a handful
# of given/ethnic names) and 㬮 (a CJK Extension A character, essentially
# unused/unknown). Every other nan4-tagged character pypinyin lists
# (攤/灘/諵) defaults to its own much more common unrelated reading (tān)
# in real sentence context instead -- a database artifact, not a usable
# reading.
#
# 婻 was tried first here and shipped for a while, but a reader reported
# 難/难 still mispronounced in many places afterward -- confirmed on
# closer look to be exactly this substitute: 婻 is so rare that neither
# iOS's nor Android's actual TTS voice has it in its own pronunciation
# lexicon the way pypinyin's dictionary does, and real engines fall back
# on an unknown character's phonetic component instead of its intended
# reading -- 婻 is 女 + phonetic 南 (nán), so it very plausibly gets read
# nán, the exact wrong reading this whole mechanism exists to avoid,
# defeating the substitution silently (no error, just the same bug back
# again). So instead of a single-character homophone, every nàn-reading
# 難/难 is substituted together with the rest of its real word for a
# genuine, common, unambiguous Mandarin synonym of the same word (e.g.
# 患難/患难 -> 禍患/祸患, 苦難/苦难 -> 苦楚/苦楚, 急難/急难 -> 禍患/祸患)
# -- see NAN4_SYNONYM_TRAILING, NAN4_SYNONYM_SPECIAL and
# NAN4_SYNONYM_ONEOFF and nan4_substitution's own comment below for the
# full word list and the reasoning for each. This changes what's actually
# "said" more than every other substitute in this file (which all swap in
# a same-meaning-adjacent homophone for one character, not a whole word),
# but is the only reliable fix given 婻's demonstrated failure mode: every
# synonym here is a common, everyday word any real TTS voice will have in
# its own lexicon, so there's no unknown-character fallback risk left.
NAN_LEADING_NAN2 = {
    "zh-hant": ["難過", "難道", "難以", "難題", "難免", "難怪", "難處", "難得",
                "難看", "難說", "難懂", "難測", "難尋", "難解", "難斷", "難擔",
                "難成", "難守", "難行", "難保", "難堪", "難當", "難言",
                "難上加難", "難明白", "難為"],
    "zh-hans": ["难过", "难道", "难以", "难题", "难免", "难怪", "难处", "难得",
                "难看", "难说", "难懂", "难测", "难寻", "难解", "难断", "难担",
                "难成", "难守", "难行", "难保", "难堪", "难当", "难言",
                "难上加难", "难明白", "难为"],
}
NAN_TRAILING_NAN2 = {
    "zh-hant": ["艱難", "為難", "刁難", "困難", "問難", "作難", "犯難",
                "產難", "兩難", "生產之難", "甚難"],
    "zh-hans": ["艰难", "为难", "刁难", "困难", "问难", "作难", "犯难",
                "产难", "两难", "生产之难", "甚难"],
}
NAN_ONEOFF_NAN2 = {
    "zh-hant": ["何等的難", "堅固城還難", "實在是難", "又大又難"],
    "zh-hans": ["何等的难", "坚固城还难", "实在是难", "又大又难"],
}
NAN_TRAILING_NAN4 = {
    "zh-hant": ["災難", "患難", "苦難", "遇難", "責難", "大難", "急難",
                "危難", "國難", "多難", "死難", "受難", "殉難", "罹難",
                "避難", "遭難", "磨難"],
    "zh-hans": ["灾难", "患难", "苦难", "遇难", "责难", "大难", "急难",
                "危难", "国难", "多难", "死难", "受难", "殉难", "罹难",
                "避难", "遭难", "磨难"],
}
NAN_ONEOFF_NAN4 = {"zh-hant": ["所遭的難"], "zh-hans": ["所遭的难"]}
NAN_PROPER_NOUN = {
    "zh-hant": ["哈難", "約哈難", "伊勒哈難", "亞珥難", "亞難尼", "亞難雅",
                "亞難", "哈薩以難"],
    "zh-hans": ["哈难", "约哈难", "伊勒哈难", "亚珥难", "亚难尼", "亚难雅",
                "亚难", "哈萨以难"],
}
NAN_CHAR = {"zh-hant": "難", "zh-hans": "难"}


def classify_nan(text, i, lang):
    """i is the index of 難/难. Returns "nan4" (disaster/calamity, noun) or
    "nan2" (difficult/hard, adjective -- also every proper noun built on
    this syllable) -- always one or the other, never left unclassified,
    the same shape as classify_dao/classify_feng/classify_liang above.
    Checked in this order: one-off literal phrases, proper nouns, THEN
    trailing nàn compounds before trailing nán compounds before leading
    nán compounds -- trailing-before-leading is load-bearing, not
    stylistic: see this function's own comment above for five confirmed
    coincidental-split false positives a leading-first check would create."""
    char = NAN_CHAR[lang]
    for w in NAN_ONEOFF_NAN2[lang]:
        start = i - w.index(char)
        if start >= 0 and text[start : start + len(w)] == w:
            return "nan2"
    for w in NAN_ONEOFF_NAN4[lang]:
        start = i - w.index(char)
        if start >= 0 and text[start : start + len(w)] == w:
            return "nan4"
    for w in NAN_PROPER_NOUN[lang]:
        for pos, c in enumerate(w):
            if c == char:
                start = i - pos
                if start >= 0 and text[start : start + len(w)] == w:
                    return "nan2"
    for w in NAN_TRAILING_NAN4[lang]:
        start = i - len(w) + 1
        if start >= 0 and text[start : i + 1] == w:
            return "nan4"
    for w in NAN_TRAILING_NAN2[lang]:
        start = i - len(w) + 1
        if start >= 0 and text[start : i + 1] == w:
            return "nan2"
    for w in NAN_LEADING_NAN2[lang]:
        if text[i : i + len(w)] == w:
            return "nan2"
    before1 = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if before1 == "是" and after1 == "的":
        return "nan2"  # 是難的/是难的, e.g. Matt 19:23, Acts 26:14
    return "nan4"


# Whole-word synonym replacements for the nàn ("disaster/calamity") reading
# -- see the IMPORTANT CAVEAT comment above classify_nan for why this is a
# word-for-word synonym swap and not a single-character homophone like
# every other substitute in this file. Checked in this priority order
# (oneoff literal phrase, then the one 3-character special case, then the
# plain 2-character trailing words), matching NAN_ONEOFF_NAN4/
# NAN_TRAILING_NAN4's own structure and reasoning above -- every word here
# is one of those same confirmed-genuine words, so no new context-checking
# logic was needed, only a synonym for each.
#
# 避難所/避难所 ("refuge", a fixed 3-character noun, 所 = "place") is its
# own entry rather than falling out of the plain 避難/避难 ("flee
# disaster") entry below, because 21 of its 22 occurrences in this corpus
# are the 3-character word, and swapping only 難/难 would leave a
# non-word, 避禍所/避祸所. 庇護所/庇护所 ("shelter/sanctuary") is a common,
# unambiguous modern synonym for the whole word.
#
# 死難/死难, 殉難/殉难, 罹難/罹难, 國難/国难, 多難/多难, 危難/危难, 責難/
# 责难 and 受難/受难 have zero occurrences in this corpus (checked
# directly against every book) -- synonyms are still given for all of
# them, for the same "never left unhandled" reason the rest of this file
# gives a synonym/homophone even for single-digit-occurrence cases: a
# future corpus edit (translation update, added footnote) could introduce
# one.
NAN4_SYNONYM_ONEOFF = {
    "zh-hant": {"所遭的難": "所遭的禍"},
    "zh-hans": {"所遭的难": "所遭的祸"},
}
NAN4_SYNONYM_SPECIAL = {
    "zh-hant": {"避難所": "庇護所"},
    "zh-hans": {"避难所": "庇护所"},
}
NAN4_SYNONYM_TRAILING = {
    "zh-hant": {
        "災難": "災禍", "患難": "禍患", "苦難": "苦楚", "遇難": "遇禍",
        "責難": "責怪", "大難": "大禍", "急難": "禍患", "危難": "禍患",
        "國難": "國禍", "多難": "多禍", "死難": "遇禍", "受難": "受苦",
        "殉難": "殉道", "罹難": "罹禍", "避難": "避禍", "遭難": "遭禍",
        "磨難": "折磨",
    },
    "zh-hans": {
        "灾难": "灾祸", "患难": "祸患", "苦难": "苦楚", "遇难": "遇祸",
        "责难": "责怪", "大难": "大祸", "急难": "祸患", "危难": "祸患",
        "国难": "国祸", "多难": "多祸", "死难": "遇祸", "受难": "受苦",
        "殉难": "殉道", "罹难": "罹祸", "避难": "避祸", "遭难": "遭祸",
        "磨难": "折磨",
    },
}


def nan4_substitution(text, i, lang):
    """i is the index of a 難/难 classify_nan has already called "nan4".
    Returns (start, end, synonym): the span [start, end) to replace (not
    just i -- the synonym replaces the whole word, same as the lookups in
    classify_nan itself) and the real, unambiguous Mandarin word to put in
    its place. Checked oneoff phrase, then the one 3-character special
    case, then the plain trailing words -- longest/most specific match
    first, so 避難所/避难所 isn't mistaken for 避難/避难 plus a stray 所.
    Always returns a span (falls back to swapping in the single character
    禍/祸 -- disaster, its own single, unambiguous reading -- for just i),
    but every nan4 occurrence actually in this corpus today matches one of
    the specific words above, so that fallback is a safety net, not a
    path exercised today."""
    char = NAN_CHAR[lang]
    for w, syn in NAN4_SYNONYM_ONEOFF[lang].items():
        start = i - w.index(char)
        if start >= 0 and text[start : start + len(w)] == w:
            return start, start + len(w), syn
    for w, syn in NAN4_SYNONYM_SPECIAL[lang].items():
        start = i - w.index(char)
        if start >= 0 and text[start : start + len(w)] == w:
            return start, start + len(w), syn
    for w, syn in NAN4_SYNONYM_TRAILING[lang].items():
        start = i - len(w) + 1
        if start >= 0 and text[start : i + 1] == w:
            return start, i + 1, syn
    return i, i + 1, "禍" if lang == "zh-hant" else "祸"


# 看 (kàn, "to see/look/watch" -- the overwhelmingly dominant default:
# 看見/看见, 看哪, 觀看/观看, 看為/看为, etc.) vs 看 (kān, "to watch over/
# guard/tend" -- 看守, 看門/看门, 看管, 108 of 2319 occurrences). Every
# other dictionary-attested kān compound (看押, 看家, 看牛, 看羊, 看場/看场,
# 看護/看护) was checked and never occurs here. 看顧/看顾 ("to care for",
# 37 occurrences) was also checked against pypinyin's own curated phrase
# dictionary, which gives it as kàn, not kān, despite the superficial
# semantic similarity to 看管/看護 -- correctly left at the default.
KAN_LEADING_KAN1 = {
    "zh-hant": ["看守", "看門", "看管"],
    "zh-hans": ["看守", "看门", "看管"],
}


def classify_kan(text, i, lang):
    """i is the index of 看. True for the "kān" reading (to watch over/
    guard/tend), False for the default "kàn" (to see/look/watch)."""
    for w in KAN_LEADING_KAN1[lang]:
        if text[i : i + len(w)] == w:
            return True
    return False


# 樂/乐 (lè, "happy/joyful" -- the dominant default: 喜樂/喜乐, 快樂/快乐,
# 歡樂/欢乐, 樂意/乐意, etc.) vs 樂/乐 (yuè, "music" -- 樂器/乐器, 奏樂/奏乐,
# 作樂/作乐, 43 of 524 occurrences). 作樂/作乐 is genuinely ambiguous in
# Mandarin (can mean "make merry" = zuòlè, or "make music" = zuòyuè), but
# every one of its 9 occurrences here is a music/instrument context (e.g.
# Ezekiel 33:32 "你如善於奏樂", Revelation 18:22 "彈琴、作樂、吹笛、吹號").
# 樂工/樂師/樂声/樂手/樂隊/乐工/乐师/乐声/乐手/乐队 were all checked and
# never occur here; 絲弦樂器/丝弦乐器 (Psalm 45:8) is just 樂器/乐器 with a
# descriptive prefix, already covered by the leading check.
LE_CHAR = {"zh-hant": "樂", "zh-hans": "乐"}
YUE_LEADING = {"zh-hant": ["樂器"], "zh-hans": ["乐器"]}
YUE_TRAILING = {"zh-hant": ["奏樂", "作樂"], "zh-hans": ["奏乐", "作乐"]}


def classify_le(text, i, lang):
    """i is the index of 樂/乐. True for the "yuè" reading (music -- 樂器/
    乐器, 奏樂/奏乐, 作樂/作乐), False for the default "lè" (happy/joyful)."""
    for w in YUE_LEADING[lang]:
        if text[i : i + len(w)] == w:
            return True
    for w in YUE_TRAILING[lang]:
        start = i - len(w) + 1
        if start >= 0 and text[start : i + 1] == w:
            return True
    return False


# 處/处 (chù, "a place" -- the overwhelmingly dominant default: 之處/之处,
# 益處/益处, 住處/住处, 難處/难处 "a difficulty" [NOT 長處/长处 "merit", a
# different character handled by classify_chang above], 處女/处女
# "virgin", the reduplicated adverb 處處/处处 "everywhere", etc.) vs 處/处
# (chǔ, "to handle/deal with/be situated" -- 處事/处事, 處死/处死, 處治/
# 处治, 相處/相处, only 8 of 812 occurrences). 到處治病/到处治病 (Luke 9:6)
# is a real coincidental split -- 到處/到处 ("everywhere") + 治病 ("heal
# disease"), NOT 處治/处治 -- guarded against explicitly, the same shape
# as 難/难's own coincidental-split collisions elsewhere in this file.
CHU_CHAR = {"zh-hant": "處", "zh-hans": "处"}
CHU3_LEADING = {
    "zh-hant": ["處事", "處死", "處治"],
    "zh-hans": ["处事", "处死", "处治"],
}
CHU3_TRAILING = {"zh-hant": ["相處"], "zh-hans": ["相处"]}


def classify_chu(text, i, lang):
    """i is the index of 處/处. True for the "chǔ" reading (to handle/
    deal with/be situated), False for the default "chù" (a place)."""
    before1 = text[i - 1] if i > 0 else ""
    for w in CHU3_TRAILING[lang]:
        if text[i - 1 : i + 1] == w:
            return True
    for w in CHU3_LEADING[lang]:
        if text[i : i + 2] == w:
            if w in ("處治", "处治") and before1 == "到":
                return False  # 到處治病/到处治病, Luke 9:6 -- see comment above
            return True
    return False


# 挑 (tiāo, "to select/carry on a shoulder pole/pick out" -- the dominant
# default: 挑選/挑选, 挑取, 挑水, 挑出, 挑錯/挑错, etc.) vs 挑 (tiǎo, "to
# incite/provoke/stir up" -- 挑唆, 挑啟爭端/挑起爭端/挑启争端/挑起争端 "stir
# up strife", 挑旺 "fan into flame", 11 of 51 occurrences). 挑戰/挑战 ("to
# challenge", a reading sometimes disputed between tiāo/tiǎo in modern
# usage) never occurs in this corpus, so that dispute never comes up here.
TIAO_CHAR = "挑"  # identical in both scripts
TIAO3_LEADING = {
    "zh-hant": ["挑唆", "挑旺", "挑啟爭端", "挑起爭端"],
    "zh-hans": ["挑唆", "挑旺", "挑启争端", "挑起争端"],
}


def classify_tiao(text, i, lang):
    """i is the index of 挑. True for the "tiǎo" reading (to incite/
    provoke/stir up), False for the default "tiāo" (to select/carry/pick
    out)."""
    for w in TIAO3_LEADING[lang]:
        if text[i : i + len(w)] == w:
            return True
    return False


# 累 -- a genuine three-way split, plus (zh-hans only) a fourth merged-in
# reading. Default "lèi" (tired/burdened -- 受累, 累著/累着, 累心, 累昏,
# 勞累/劳累, 覺累/觉累, 所累, 累住, and the proper noun 迦累得 "Galeed",
# declined the same way 給/给 and 傳/传 were). "lei3" (lěi, to accumulate/
# implicate -- 連累/连累, 累代). "lei2" (léi, entangled/piled-up/
# burdensome -- 累贅/累赘, 纏累/缠累). zh-hans only: 纍 (always léi,
# "piled up/hanging in clusters") is a separate character in zh-hant --
# already fully unambiguous there, the same shape as 只/扎/哄/斗/占/脏's
# own zh-hans-only merges -- but zh-hans's OpenCC conversion merges it
# into 累. Confirmed by an exact count match (32 zh-hant 累 occurrences +
# 5 zh-hant 纍 occurrences = 37 zh-hans 累 occurrences). Covers the
# reduplicated adverb 累累/纍纍 ("in clusters/hanging heavily", Song of
# Solomon 7:7,7:8 -- detected by either neighbor also being 累) and the
# single 厚密累垂/厚密纍垂 (Song of Solomon 5:11).
#
# 累代 (lěi) and 纏累/缠累 (léi) are a softer call than anything else in
# this block: pypinyin's own bare-word lookup disagrees (gives lèi for
# both), but 累代 fits the same "repeated-over-time" morphological family
# as 累次/累月/累年/累世 (all lěi) -- and pypinyin's own phrase-level entry
# for the 4-char idiom 經年累月/经年累月 correctly tags THAT lěi even
# though its bare 2-char lookups are wrong, which is internal
# inconsistency in pypinyin's own data, not real evidence against lěi
# here. 纏累/缠累's léi reading is a single-occurrence judgment call on
# the same "entangling encumbrance" semantic family as 累贅/纍纍.
LEI_CHAR = "累"  # identical in both scripts
LEI3_TRAILING = {"zh-hant": ["連累"], "zh-hans": ["连累"]}
LEI3_LEADING = ["累代"]  # identical in both scripts
LEI2_LEADING = {"zh-hant": ["累贅"], "zh-hans": ["累赘"]}
LEI2_TRAILING = {"zh-hant": ["纏累"], "zh-hans": ["缠累"]}


def classify_lei(text, i, lang):
    """i is the index of 累. Returns "lei3" (lěi, to accumulate/implicate),
    "lei2" (léi, entangled/piled-up/burdensome -- also, zh-hans only, the
    merged-in reading of the separate traditional character 纍), or None
    to leave it as the default "lèi" (tired/burdened)."""
    before1 = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if lang == "zh-hans":
        if before1 == LEI_CHAR or after1 == LEI_CHAR:
            return "lei2"
        if text[i - 1 : i + 2] == "密累垂":
            return "lei2"
    for w in LEI3_TRAILING[lang]:
        if text[i - len(w) + 1 : i + 1] == w:
            return "lei3"
    for w in LEI3_LEADING:
        if text[i : i + len(w)] == w:
            return "lei3"
    for w in LEI2_LEADING[lang]:
        if text[i : i + len(w)] == w:
            return "lei2"
    for w in LEI2_TRAILING[lang]:
        if text[i - len(w) + 1 : i + 1] == w:
            return "lei2"
    return None


# 仆 -- zh-hans only, the same merge shape as 只/扎/哄/斗/占/脏/累's own 纍:
# zh-hant keeps this fully unambiguous via two separate characters, 僕
# (pú, "servant", 1062 occurrences -- 僕人/仆人, 臣僕/臣仆, 婢僕/婢仆, etc.)
# and 仆 (pū, "to fall/collapse", 75 occurrences -- almost entirely 仆倒
# "to fall down", plus one zh-hant "仆到" variant spelling of the same
# word). zh-hans merges both into 仆 (1137 total, confirmed exactly
# 1062+75).
#
# A reader reported Psalm 36:1 specifically ("耶和華的僕人"/"耶和华的仆人",
# "the servant of the LORD") sounding wrong -- that's the pú/servant sense,
# the MAJORITY reading here, not the rarer pū/fall one. That ruled out the
# first design tried (substitute only the pū minority, leave pú as an
# unmarked default): if the default itself is what a real device voice gets
# wrong, leaving it unmarked would ship without fixing the very verse that
# was reported. So, like 難/难's own nán/nàn, both readings are substituted
# explicitly and nothing is left to the voice's own guess:
# pú (servant) -> 菩 (as in 菩薩/菩萨, 菩提 -- unambiguous, always pú),
# pū (fall) -> 扑 (as in 撲克/扑克, 撲滅/扑灭 -- unambiguous, always pū).
#
# A real false positive was found and guarded while classifying the pū
# side: 臣僕到了/臣仆到了 and 差遣臣僕到/差遣臣仆到 (1 Chronicles 19:2,
# 2 Samuel 10:2, 1 Kings 20:6, 2 Chronicles 32:9) are 臣僕/臣仆
# ("a servant/official", pú) followed by the unrelated verb 到 ("arrived
# at/to") -- not the word 仆到, a rare spelling of 仆倒 "fall down" that
# does genuinely occur once (Ezekiel 32:20, "在被殺的人中仆到"/
# "在被杀的人中仆到"). Guarded by excluding "到" as a pū-trigger
# specifically when "臣" immediately precedes 仆.
PU1_FOLLOWING = set("倒")


def classify_pu(text, i):
    """i is the index of 仆 (zh-hans only). Returns "pu1" for the pū reading
    (to fall/collapse -- 仆倒, and the rare variant spelling 仆到) or "pu2"
    for pú (servant) -- every occurrence gets one or the other, nothing is
    left unmarked (see the comment above for why)."""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if after1 in PU1_FOLLOWING:
        return "pu1"
    before1 = text[i - 1] if i > 0 else ""
    if after1 == "到" and before1 != "臣":
        return "pu1"
    return "pu2"


# 的 -- found during a follow-up audit prompted by the 難/难 bug above: not
# one of the 60-some characters this file already disambiguates (its
# overwhelming default reading, the toneless possessive/attributive
# particle "de", is correct for all but a literal handful of this
# character's 97,692 occurrences -- by far the single most common
# character in this corpus), but it does have two real, rare alternate
# readings, and one of them turns out to be genuinely attested here: dí,
# as in 的確/的确 ("indeed/certainly/truly"), 2 genuine occurrences
# (Genesis 15:13 "你要的確知道"/"你要的确知道", "know of a surety", and
# Psalm 93:5 "你的法度最的確"/"你的法度最的确", "thy testimonies are very
# sure") -- both confirmed by reading the actual verse, not guessed from
# the substring alone. A third, coincidental match (Hebrews 11:1, "是未見
# 之事的確據"/"是未见之事的确据", "the evidence of things not seen") is a
# false positive exactly like this file's other leading/trailing-compound
# collisions: that's "...之事的" (particle) + "確據/确据" ("evidence", a
# real, unrelated word) splitting the same way, not the word 的確/的确 at
# all -- guarded by excluding 據/确 as the next character, the one word
# that can coincide here (checked against every occurrence in this
# corpus, not guessed).
#
# No single-character homophone substitute is needed here (unlike 難/难's
# own nàn): 的確/的确 is replaced with its whole-word synonym 確實/确实
# (quèshí, "indeed/certainly" -- an unrelated but completely common,
# single-reading word), the same whole-word-synonym approach nan4 now
# uses and for the same reason -- a word-level swap is simpler and more
# certain to be read correctly than hunting for a rare homophone for a
# character whose default reading is this dominant.
DI_WORD = {"zh-hant": "的確", "zh-hans": "的确"}
DI_SYNONYM = {"zh-hant": "確實", "zh-hans": "确实"}
DI_FOLLOWING_EXCLUDE = {"zh-hant": "據", "zh-hans": "据"}


def di_substitution(text, i, lang):
    """i is the index of a 的 that might start the word 的確/的确 (dí,
    "indeed/certainly"). Returns (start, end, synonym) if this is a
    genuine occurrence of that word, or None if it's the default
    particle reading (including the one coincidental 的+確據/确据 split
    in this corpus) -- most 的 occurrences never reach this function at
    all (see the main loop below, which only calls it when the very next
    character is 確/确 in the first place)."""
    w = DI_WORD[lang]
    if text[i : i + len(w)] != w:
        return None
    after2 = text[i + len(w)] if i + len(w) < len(text) else ""
    if after2 == DI_FOLLOWING_EXCLUDE[lang]:
        return None
    return i, i + len(w), DI_SYNONYM[lang]


# 給/给 -- found the same way as 的 above (a follow-up audit prompted by
# the 難/难 bug), and not handled by this file at all before now. Default
# gěi ("to give") is correct for the overwhelming majority of this
# character's occurrences, but 供給/供给 (gōngjǐ, "to supply/provide for")
# is a real, different word using the jǐ reading -- confirmed genuine for
# all 34 occurrences in this corpus by reading each one (e.g. Philippians
# 4:16 "也是供給我需用的", "ye also sent... unto my necessity"; Acts 6:1
# "日用的供給上忽略了他們", "widows were neglected in the daily
# ministration"). Three other superficially plausible jǐ-reading
# candidates -- 給以/给以 ("to grant"), 自給/自给 ("self-sufficient"),
# 日給/日给 and 月給/月给 (wage-related) -- were checked and are ALL
# coincidental leading/trailing-compound false positives, the same shape
# as this file's other collisions: every single occurrence is actually
# 給/给 (gěi, "to give to") immediately preceded or followed by an
# unrelated word that happens to end or start the same way (給以色列/给
# 以色列 "to Israel", 親自給/亲自给 "personally give", 昔日給/昔日给
# "formerly gave", 歲月給/岁月给 "the years to"), never the words
# themselves -- so, unlike 供給/供给, none of them get a jǐ entry here.
#
# Substituted with the whole-word synonym 供應/供应 (gōngyìng, "to
# supply/provide"), the same approach as 難/难's nàn and 的確/的确 above,
# rather than a single-character homophone for jǐ.
GEI_CHAR = {"zh-hant": "給", "zh-hans": "给"}
GEI_WORD = {"zh-hant": "供給", "zh-hans": "供给"}
GEI_SYNONYM = {"zh-hant": "供應", "zh-hans": "供应"}


def gei_substitution(text, i, lang):
    """i is the index of a 給/给 that might end the word 供給/供给 (jǐ,
    "to supply/provide for"). Returns (start, end, synonym) if so, or
    None to leave it as the default gěi ("to give")."""
    w = GEI_WORD[lang]
    start = i - len(w) + 1
    if start >= 0 and text[start : i + 1] == w:
        return start, i + 1, GEI_SYNONYM[lang]
    return None


# 要 -- found the same way as 的/給 above. Default yào ("want/will/need",
# the vast majority of this character's 16,696 occurrences, and every
# common compound checked -- 需要, 重要, 必要, 將要/将要, 主要-- stays
# yào) is correct almost everywhere, including the large majority of
# cases where 要 happens to be followed by 求 (e.g. 你們要求善/你们要求善,
# Amos 5:14 "seek good" -- that's "要[求善]", "[you] should [seek good]",
# not the compound 要求): checked all 27 such occurrences individually,
# and only 3 are genuinely the compound 要求 (yāoqiú, "to request/
# demand"): Nehemiah 2:4 "你要求甚麼"/"你要求什么" ("For what dost thou
# make request"), Acts 23:20 "要求你明天帶下保羅"/"要求你明天带下保罗"
# ("desire thee that thou wouldest bring down Paul"), and Acts 3:2
# "要求進殿的人賙濟"/"要求进殿的人赒济" ("asked alms of them that entered
# into the temple"). Given only 3 genuine occurrences out of 16,696, this
# is matched as an exact oneoff phrase per occurrence, the same shape as
# NAN_ONEOFF_NAN4/DI_WORD's own oneoff checks above, rather than a general
# word-boundary rule that would risk over-triggering on the other ~16,600.
# Substituted with a single-character homophone, 腰 (yāo, "waist" -- an
# everyday, unambiguous, single-reading character), since unlike 難/难's
# nàn or 的/給's rare readings, a safe one exists here.
YAO1_ONEOFF = {
    "zh-hant": ["要求甚麼", "要求你明天", "要求進殿的人"],
    "zh-hans": ["要求什么", "要求你明天", "要求进殿的人"],
}


def yao_substitution(text, i, lang):
    """i is the index of a 要 that might start one of the 3 known-genuine
    要求 (yāoqiú) occurrences. Returns True if so (substitute 腰 at i), or
    False to leave it as the default yào."""
    for w in YAO1_ONEOFF[lang]:
        if text[i : i + len(w)] == w:
            return True
    return False


# 切 -- found the same way. Default qiè (as in 一切/一切, "all/every" --
# by far the dominant reading here) is correct almost everywhere, but the
# literal "to cut" reading, qiē, is genuinely attested in this corpus's
# sacrifice/butchering passages: 切成/切成 ("cut into [pieces]", 9
# occurrences, e.g. 1 Samuel 11:7 "切成塊子"/"切成块子", Judges 19:29
# "切成十二塊"/"切成十二块") and 切開/切开 ("cut open", 1 occurrence,
# 1 Samuel 11:7's own second half, "也必這樣切開他的牛"/"也必这样切开他
# 的牛"). Two superficially plausible matches, 一切成聖的人/一切成圣的人
# ("all that are sanctified", Acts 20:32, 26:18) and 一切為奴的/一切为奴
# 的 and 一切作X ("all who are/do X", 11 occurrences checked), are
# coincidental leading-compound false positives -- genuinely "一切"
# (qiè) + "成聖/為奴/作X" (an unrelated following word), not the word
# 切成/切為/切作 at all -- guarded by excluding a preceding 一.
#
# No safe single-character homophone exists for qiē (the only candidates
# pypinyin lists are obscure CJK-extension characters, the same shape as
# 難/难's own nàn), so this is substituted with a whole-word synonym
# instead: 切成 -> 剁成 (duòchéng, "to chop/cut into"), 切開/切开 ->
# 割開/割开 (gēkāi, "to cut open" -- 割 itself is one of this corpus's
# most common characters via 割禮/割礼 "circumcision").
QIE_CHAR = "切"  # identical in both scripts
QIE_SYNONYM = {
    "zh-hant": {"切成": "剁成", "切開": "割開"},
    "zh-hans": {"切成": "剁成", "切开": "割开"},
}


def qie_substitution(text, i, lang):
    """i is the index of a 切 that might start 切成/切開/切开 (qiē, "to
    cut"). Returns (start, end, synonym) if so, or None to leave it as
    the default qiè ("all/every", as in 一切/一切)."""
    before1 = text[i - 1] if i > 0 else ""
    for w, syn in QIE_SYNONYM[lang].items():
        if text[i : i + len(w)] == w:
            if w.endswith("成") and before1 == "一":
                continue  # 一切成聖/一切成圣 ("all who are sanctified"), not 切成
            return i, i + len(w), syn
    return None


# 甚 -- zh-hant only (zh-hans never uses this character to mean "what" --
# it writes 什么 instead, a different, already-unambiguous character, so
# this never fires there at all: checked, 0 of 419 zh-hans occurrences of
# 甚 are ever followed by 麼/么). In zh-hant, 甚 is genuinely two different
# words depending on what follows: 甚麼 (shénme, "what" -- the formal/
# literary spelling of 什麼, 1,057 of 1,476 occurrences) vs. plain 甚
# meaning "very/extremely" (shèn, as in 甚至 "even/to the extent that",
# 甚好/甚大/甚多/甚善, 419 occurrences) -- checked every occurrence by this
# simple rule (confirmed exhaustively, not sampled: every single zh-hant
# occurrence is one or the other, nothing left over). Substituted with a
# single-character homophone, 神 (shén -- this app's own single most
# common word, "God", and not otherwise handled by this file), only for
# the 甚麼 case; plain 甚 (shèn) is left untouched since that's already
# the correct default reading.
def shen2_substitution(text: str, i: int) -> bool:
    """i is the index of a 甚 that might start 甚麼/甚么 (shén, "what").
    Returns True if so (substitute 神 at i), or False to leave it as the
    default shèn ("very/extremely")."""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    return after1 in "麼么"


# 血 -- pypinyin already gets the overwhelming majority of this corpus's
# 527 occurrences right by context (confirmed: the literary xuè, as in
# 血氣/血肉/羊羔的血, is correct and left untouched everywhere it's given).
# But it wrongly falls back to the colloquial xiě for every one of the 39
# occurrences of 流血 (liúxuè, "to shed blood"/"bloodshed" -- all 39
# checked are this same formal, literary idiom: 殺人流血/杀人流血 "to
# murder and shed blood", 流血的罪/冤/事/仇/報, never a casual "cut
# yourself and bleed" sense). A 40th xiě occurrence, Proverbs 30:33's
# "出血" (chūxiě, "to bleed" -- a nosebleed), is a genuinely different,
# correctly-colloquial compound and is left alone; the narrow "preceded
# by 流" check below doesn't touch it.
#
# No safe single-character xuè homophone exists among common characters
# (血 itself aside, pypinyin's own dictionary lists almost nothing else at
# this reading above the rarest CJK-extension ideographs) except one:
# 謔/谑 (xuè, "to joke/jest" -- unambiguous, single-reading, moderately
# common via 戲謔/戏谑 "to tease"), in Big5/GB2312 respectively.
XUE_HOMOPHONE = {"zh-hant": "謔", "zh-hans": "谑"}


def xue4_substitution(text: str, i: int) -> bool:
    """i is the index of a 血 that might be the second character of 流血
    (liúxuè, "to shed blood"). Returns True if so (substitute at i), or
    False to leave it as the default reading pypinyin already gives
    correctly everywhere else."""
    before1 = text[i - 1] if i > 0 else ""
    return before1 == "流"


# 削 -- a different, isolated bug: pypinyin's dictionary has a strong
# 刀削麵/刀削面 ("dāoxiāomiàn", a noodle dish) entry that hijacks
# segmentation whenever 削 is directly preceded by 刀, regardless of
# what follows -- wrongly giving the colloquial xiāo even in Isaiah
# 18:5's 鐮刀削去嫩枝/镰刀削去嫩枝 ("he shall cut off the sprigs with a
# pruning hook"), which is actually the ordinary literary xuē (confirmed:
# every other 削 in this corpus, none of them preceded by 刀, is already
# correctly xuē, and this is the corpus's only 刀削 occurrence in either
# script -- checked by direct count). Substituted with a single-character
# homophone, 靴 (xuē, "boot" -- unambiguous, single-reading, common).
def xue1_substitution(text: str, i: int) -> bool:
    """i is the index of a 削 immediately preceded by 刀. Returns True if
    so (substitute 靴 at i), or False to leave it as the default (correct
    almost everywhere else) xuē."""
    return i > 0 and text[i - 1] == "刀"


# 落 -- pypinyin gets every bare occurrence right (confirmed by checking
# what follows it across this whole corpus: luò in every single case
# except two specific following characters). But it defaults wrongly to
# the colloquial là whenever 落 is immediately followed by 下 or 了 (31 of
# 32 such occurrences in zh-hant; zh-hans gets 8 of its own 31 right by
# luck, apparently because its dictionary has phrase entries for 坠落/败落
# keyed by the simplified characters 坠/败 that zh-hant's own 墜落/敗落
# don't match -- not worth special-casing since substituting an
# already-correct position with a luò homophone is still correct).
# Checked every one of these occurrences' context: all are "to fall/set/
# decline" (日頭落下/日头落下 "the sun set", 落了空 "came to nothing",
# 敗落/败落 "declined/fell into ruin", 墜落/坠落 "fell/plunged", 脫落/脱落
# "came off"), never the genuinely colloquial là sense (e.g. "丟三落四/丢
# 三落四", "left behind" -- not attested anywhere in this corpus). One
# exception, Deuteronomy 23:11's "日落了" ("the sun had set"), is already
# correctly luò by pypinyin (apparently via a direct 日落 dictionary
# entry) -- harmless to also substitute there, same reasoning as above.
# Substituted with a single-character homophone, 洛 (luò -- unambiguous,
# single-reading, common via place names like 洛杉磯/洛杉矶 "Los
# Angeles"), identical in both scripts.
def luo_substitution(text: str, i: int) -> bool:
    """i is the index of a 落 that might be immediately followed by 下 or
    了. Returns True if so (substitute 洛 at i), or False to leave it as
    the default (correct everywhere else) luò."""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    return after1 in "下了"


# 分 (fēn, "to divide/separate" -- the dominant reading in this corpus:
# 分開/分开 "to divide/separate" on its own, 分為/分为 "divided into",
# 分別/分别 "to distinguish", bare verb usage) vs 分 (fèn, a noun suffix --
# 名分/名分 "status", 本分/本分 "duty", 身分/身分 "identity", 分外/分外
# "exceedingly", 分量/分量 "weight/amount", 年分/年分 "a given year" --
# also genuinely common here). pypinyin gets the fèn-noun compounds right,
# and gets every bare 分 right too -- except for 5 occurrences across this
# whole corpus where 分 is immediately preceded by 水 ("water"): a 水分
# ("moisture", a fèn-noun in modern Chinese) dictionary entry hijacks the
# segmentation even though none of these 5 are that word. Checked every
# one of them individually: Genesis 1:6 "將水分為上下/将水分为上下" ("let
# it divide the waters from the waters"), Genesis 1:7 "空氣以上的水分開
# 了/空气以上的水分开了" ("the waters which were above the firmament"),
# Exodus 14:16 "把水分開/把水分开" ("divide it"), Isaiah 63:12 "將水分開/
# 将水分开" ("divided the water before them") are all genuinely fēn
# (divide) misread as fèn; the fifth, Job 38:25 "誰為雨水分道/谁为雨水分
# 道" ("divided a watercourse"), happens to already be correctly fēn by
# pypinyin despite the same 水-preceding shape -- harmless to also
# substitute there, same reasoning as 落's own one already-correct
# exception above. Substituted with a single-character homophone, 芬
# (fēn -- unambiguous, single-reading, common via 芬蘭/芬兰 "Finland" and
# 芬芳 "fragrant"), identical in both scripts.
def fen1_substitution(text: str, i: int) -> bool:
    """i is the index of a 分 that might be immediately preceded by 水.
    Returns True if so (substitute 芬 at i), or False to leave it as the
    default (correct everywhere else) fēn/fèn."""
    return i > 0 and text[i - 1] == "水"


# The opposite direction of the same character, zh-hant only: 過分/过分
# ("excessive/going too far," Ecclesiastes 7:16, 7:17, Zechariah 1:15)
# and 應分/应分 ("one's proper due," Luke 17:10) are all genuinely fèn,
# already read correctly by simplified's own dictionary but defaulting
# wrong to fēn in traditional -- the same traditional-dictionary-gap
# shape as 了結/了结 just above. Substituted with 份 (fèn, unambiguous in
# practice -- common via 部份/部分 and 身份, lists only an archaic,
# essentially unused secondary bīn reading of its own).
FEN4_LEADING = {"過", "應"}


def fen4_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 分 that might be immediately preceded by 過 or
    應 (zh-hant only -- see the comment above)."""
    return lang == "zh-hant" and i > 0 and text[i - 1] in FEN4_LEADING


# 似 (sì, "to resemble/be like" -- the dominant reading in this corpus, and
# the one pypinyin gets right for its most common compounds: 相似/好似/
# 恰似/宛似/貌似/类似/似乎, and even 相似的 (the 的 there is a separate
# trailing particle, not the grammatical suffix below -- confirmed, see
# next sentence) all correctly sì. The rare shì reading is a narrow
# grammatical suffix, "X似的" ("as if X"), attached directly after a noun
# or clause -- not attested anywhere in this corpus at all (exhaustively
# checked all 41-43 occurrences across both scripts). Despite that,
# pypinyin defaults several compounds it doesn't recognize to the rare shì
# anyway: 勝似/胜似 and 強似/强似 ("better/stronger than" -- zh-hant only;
# zh-hans's own dictionary happens to already get these two right), 苦似
# ("as bitter as"), 新似 ("new as"), and 乃似 ("the tongue is like...",
# Proverbs 10:20's "義人的舌乃似高銀/义人的舌乃似高银") -- all genuinely sì,
# all misread shì. Matched by the preceding character (識別字集 the same
# shape as 刀/削 and 水/分 above): substituting is harmless even on
# zh-hans's two already-correct positions, same reasoning as 落's own
# already-correct exception. Substituted with a single-character
# homophone, 祀 (sì -- unambiguous, single-reading, common via 祭祀
# "sacrifice/worship" -- fittingly on-theme too), identical in both
# scripts.
SI4_LEADING = "新強强勝胜苦乃"


def si4_substitution(text: str, i: int) -> bool:
    """i is the index of a 似 that might be immediately preceded by one of
    the known-genuine sì-leading characters this corpus actually uses.
    Returns True if so (substitute 祀 at i), or False to leave it as the
    default (correct everywhere else) sì/shì."""
    return i > 0 and text[i - 1] in SI4_LEADING


# 乘 (chéng, "to ride/multiply" -- the dominant reading, and the one
# pypinyin gets right for all 10 of this corpus's "to ride upon" verb
# occurrences: 乘旋風/乘旋风 "rode the whirlwind", 乘馬/乘马 "rode on
# horses", 乘駕/乘驾 "rode upon", 乘船/乘船 "sailed in a ship"). The rare
# shèng reading is the classical measure word for a horse-drawn vehicle
# (as in 千乘之國/千乘之国 "a kingdom of a thousand chariots") -- pypinyin
# doesn't appear to carry this reading at all (confirmed: it gives chéng
# even for that textbook idiom in isolation), so it also misreads this
# corpus's own one occurrence, Song of Solomon 3:9's "一乘華轎/一乘华轿"
# ("King Solomon made himself a chariot/palanquin" -- 一乘, "one
# [vehicle]", is this same classical measure-word usage). A true one-off:
# checked, this corpus's only "一乘" anywhere in either script. Substituted
# with a single-character homophone, 剩 (shèng -- unambiguous,
# single-reading, common via 剩下 "left over"), identical in both scripts.
SHENG4_ONEOFF = "一乘"  # identical in both scripts


def sheng4_substitution(text: str, i: int) -> bool:
    """i is the index of a 乘 that might be the corpus's one genuine shèng
    (measure-word) occurrence. Returns True if so (substitute 剩 at i), or
    False to leave it as the default (correct everywhere else) chéng."""
    return i > 0 and text[i - 1 : i + 1] == SHENG4_ONEOFF


# 鑽/钻 (zuān, "to drill/bore into" -- the dominant reading, and correct
# for this corpus's one verb occurrence, 2 Kings 12:9's "鑽了一個窟窿/钻了
# 一个窟窿" "bored a hole"). The noun reading, zuàn ("diamond" -- as in
# 金剛鑽/金刚钻, the idiom "没有金刚钻，别揽瓷器活"), is what pypinyin
# already gets right for that exact idiom -- but this corpus's own two
# occurrences, Ezekiel 3:9 and Jeremiah 17:1, both spell the same word
# 金鋼鑽/金钢钻 (鋼/钢 "steel", a homophone of 剛/刚 "hard/strong" the
# translators evidently used interchangeably here), which pypinyin's
# dictionary doesn't recognize as the same compound -- so it falls back to
# the bare character's dominant zuān instead of the correct zuàn. Matched
# by the two preceding characters. Substituted with a single-character
# homophone, 攥 (zuàn -- unambiguous, single-reading, "to clutch/grasp"),
# identical in both scripts.
JINGANG_PRECEDING = {"zh-hant": "金鋼", "zh-hans": "金钢"}


def zuan4_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 鑽/钻 that might be immediately preceded by
    金鋼/金钢. Returns True if so (substitute 攥 at i), or False to leave
    it as the default (correct everywhere else) zuān."""
    return i >= 2 and text[i - 2 : i] == JINGANG_PRECEDING[lang]


# 幾/几 (jǐ, "how many/several" -- the dominant reading, correct for every
# other occurrence in both scripts: 幾個/几个, 幾時/几时, 幾年/几年, etc.)
# vs 幾/几 (jī, "almost/nearly", only ever attested in this corpus as
# 幾乎/几乎 -- 18 occurrences in each script, no other jī-compound, e.g.
# 庶幾/庶几 or 幾希/几希, appears at all). pypinyin's own phrase dictionary
# does correctly carry 几乎 -> jī hū for SIMPLIFIED text, but has no
# equivalent entry for the TRADITIONAL spelling 幾乎 at all, so it falls
# back to the bare character's dominant single-char jǐ for every one of
# zh-hant's 18 occurrences (confirmed: looking up "几乎" directly in
# pypinyin's phrases_dict finds it; "幾乎" isn't there). Simplified text
# mostly gets this right through the phrase dict, but not reliably --
# segmentation still misses it in at least one spot (Exodus 13:15's "法
# 老幾乎不容我們去/法老几乎不容我们去"), giving the wrong jǐ there too.
# Matched by the following character (the same shape as 落/分/似ʼs own
# following/preceding-character checks above); harmless to also
# substitute zh-hans's already-correct 17 positions, same reasoning as
# those three. Substituted with a single-character homophone, 基 (jī --
# unambiguous, single-reading, common via 基礎/基础 "foundation"),
# identical in both scripts.
def ji1_substitution(text: str, i: int) -> bool:
    """i is the index of a 幾/几 that might be immediately followed by 乎.
    Returns True if so (substitute 基 at i), or False to leave it as the
    default (correct almost everywhere else) jǐ."""
    return i + 1 < len(text) and text[i + 1] == "乎"


# 載/载 (zài, "to record/carry" -- the dominant reading, correct for every
# other occurrence in this corpus: 記載/记载 "recorded", 裝載/装载
# "loaded/carried", 載入/载入 "entered into [a record]", 所載/所载 "as
# recorded"). The rare zǎi reading is the classical measure word for a
# year/period of time (as in 三年五載/三年五载 "three to five years",
# 一年半載/一年半载 "a year or so") -- genuinely attested in this corpus's
# only three occurrences of "一載/一载、二載/二载、半載/半载" (Daniel 7:25,
# Daniel 12:7, both "圣民必交付他手一载、二载、半载" -- "[the saints] shall
# be given into his hand... for a time, times, and the dividing of time";
# Revelation 12:14's own "一載二載半載/一载二载半载" without the commas),
# where 一載/一载, 二載/二载 and 半載/半载 are each a time-period count
# ("a year/time", "two years/times", "half a year/time"), not the verb.
# pypinyin's own phrase dictionary does recognize 半载/一年半载 as zǎi in
# isolation, but not reliably in this corpus's actual sentence context
# (confirmed: every single occurrence across these 3 verses, including
# the trailing 半載/半载, is misread zài). Matched by the preceding
# character, the same shape as 落/分/似/幾 above. Substituted with a
# single-character homophone, 宰 (zǎi -- unambiguous, single-reading,
# common via 主宰 "sovereign/to rule"), identical in both scripts.
ZAI3_LEADING = "一二半"  # identical in both scripts


def zai3_substitution(text: str, i: int) -> bool:
    """i is the index of a 載/载 that might be immediately preceded by 一,
    二, or 半. Returns True if so (substitute 宰 at i), or False to leave
    it as the default (correct everywhere else) zài."""
    return i > 0 and text[i - 1] in ZAI3_LEADING


# 模 (mó, "model/pattern" -- the dominant reading, correct for every
# 規模/规模 "scale/scope" and 模範/模范 "role model" occurrence in this
# corpus). The rare mú reading is the standalone word 模樣/模样
# ("appearance/shape/likeness"), genuinely attested 4 times: 2 Corinthians
# 11:13 "基督使徒的模樣/基督使徒的模样" ("apostles of Christ" [in
# disguise]), Romans 8:29 "祂兒子的模樣/祂儿子的模样" ("conformed to the
# image of his Son"), Ezekiel 10:22 "他們臉的模樣/他们脸的模样" ("the
# appearance of their faces"), Isaiah 44:13 "劃了模樣/划了模样" ("marks
# out its shape") -- all genuinely mú, all misread mó by pypinyin. Two
# superficially identical character sequences, 2 Kings 16:10's "規模樣式/
# 规模样式" and Ezekiel 43:11's "規模、樣式/规模、样式", are coincidental:
# really 規模/规模 ("pattern", ending in 模) immediately followed by an
# unrelated 樣式/样式 ("style"), not the word 模樣/模样 at all -- guarded
# against by excluding a preceding 規/规, the same shape as 切/qiē's own
# "一切成" guard above. No safe single-character homophone exists for mú
# (the only candidate, 毪, is too obscure to be safe and isn't even in
# Big5), so this is substituted with a whole-word synonym instead: 模樣/
# 模样 -> 樣子/样子 (yàngzi, "appearance/shape" -- a common, everyday
# synonym that fits all 4 contexts).
MU2_SYNONYM = {"zh-hant": "樣子", "zh-hans": "样子"}
GUI_PRECEDING = {"zh-hant": "規", "zh-hans": "规"}


# 耶 -- this corpus's single biggest find. The default/dominant reading
# for every other name this character transliterates (耶路撒冷/耶路撒冷
# "Jerusalem", 耶布斯/耶布斯 "Jebus", 耶西/耶西 "Jesse", 耶拉篾/耶拉篾
# "Jerahmeel", etc.) is yé, in both scripts alike -- genuinely correct,
# left untouched. But 耶和華/耶和华 ("Yēhéhuá", the LORD's name -- 6,982
# occurrences) and 耶穌/耶稣 ("Yēsū", Jesus -- 1,640 occurrences) are a
# separate, specific transliteration convention using yē instead, and
# pypinyin's phrase dictionary only carries the SIMPLIFIED entries for
# both (耶和华, 耶稣) -- it has no equivalent TRADITIONAL entries at all,
# so every single zh-hant occurrence of 耶和華/耶穌 (all 8,622 of them,
# confirmed: this corpus's zh-hant 耶和華+耶穌 count exactly equals
# zh-hans's own yē-read count, with zero exceptions on either side) falls
# back to the bare character's dominant yé instead of the correct yē.
# zh-hans needs no fix at all here -- confirmed by direct count, every
# one of its own 8,622 耶和华/耶稣 occurrences is already yē. Matched by
# the two trailing characters (和華) or one (穌) -- written as the literal
# TRADITIONAL strings, so this check naturally never matches zh-hans's
# own 和华/稣 spelling and never fires there, the same shape as 甚/甚麼's
# own zh-hant-only scoping above (no explicit lang branch needed).
# Substituted with a single-character homophone, 椰 (yē -- unambiguous,
# single-reading, common via 椰子 "coconut"), identical in both scripts.
def ye1_substitution(text: str, i: int) -> bool:
    """i is the index of a 耶 that might start 耶和華 or 耶穌 (TRADITIONAL
    spelling only -- see comment above for why this never matches
    zh-hans). Returns True if so (substitute 椰 at i), or False to leave
    it as the default (correct everywhere else, both scripts) yé."""
    return text[i + 1 : i + 3] == "和華" or (i + 1 < len(text) and text[i + 1] == "穌")


# The same bug (a traditional compound pypinyin's phrase dictionary
# doesn't carry, even though its simplified counterpart is correct)
# turned up four more times once found via 耶和華/耶穌 -- found this time
# systematically: every character common to both scripts was compared for
# a reading split in one script but not the other, rather than checked
# one at a time. Each pair below is confirmed the same way: the
# traditional compound, tested directly, comes out wrong; the simplified
# one comes out right; and the corpus's own traditional occurrence count
# for the exact compound matches the simplified side's count of the
# correct reading exactly, with zero stray occurrences elsewhere needing
# an exclusion guard.
#
# 答應/答应 (dāyìng, "to respond/agree" -- vs 回答/回答 "to answer", dá,
# correct and untouched, 508 of 523 occurrences). 15 occurrences, all in
# contexts like "求告，却无人答应"/"求告，卻無人答應" ("cried, but no one
# answered/responded"). Substituted 答 -> 搭 (dā, unambiguous, via 搭配
# "to pair/match").
DAYING_WORD = "答應"


def da1_substitution(text: str, i: int) -> bool:
    """i is the index of a 答 that might start traditional-spelled 答應.
    Returns True if so (substitute 搭 at i), or False to leave it as the
    default (correct everywhere else, both scripts) dá."""
    return text[i : i + len(DAYING_WORD)] == DAYING_WORD


# 測度/测度 (cèduó, "to fathom/estimate" -- vs the ordinary noun/verb 度,
# dù, "degree/to pass [time]", correct and untouched elsewhere). 9
# occurrences, all "不可測度"/"不可测度", "無法測度"/"无法测度" and similar
# ("cannot be fathomed"). Substituted 度 -> 奪 (duó, unambiguous, via 奪取
# "to seize").
def duo2_substitution(text: str, i: int) -> bool:
    """i is the index of a 度 that might be the second character of
    traditional-spelled 測度 (i.e. immediately preceded by 測). Returns
    True if so (substitute 奪 at i), or False to leave it as the default
    (correct everywhere else, both scripts) dù."""
    return i > 0 and text[i - 1] == "測"


# 抹牆/抹墙 (mòqiáng, "to plaster a wall" -- vs the ordinary verb 抹, mǒ,
# "to wipe/apply", correct and untouched elsewhere). 4 occurrences, all
# Ezekiel's "未泡透灰抹牆的人"/"未泡透灰抹墙的人" ("that daub it with
# untempered mortar"). Substituted 抹 -> 末 (mò, unambiguous, via 末了
# "finally/at last" -- already used elsewhere in this file as a different
# character's own substitute, harmless to reuse for a different original
# character at a different text position).
MOQIANG_WORD = "抹牆"


def mo4_substitution(text: str, i: int) -> bool:
    """i is the index of a 抹 that might start traditional-spelled 抹牆.
    Returns True if so (substitute 末 at i), or False to leave it as the
    default (correct everywhere else, both scripts) mǒ."""
    return text[i : i + len(MOQIANG_WORD)] == MOQIANG_WORD


# 背負/背负 (bēifù, "to carry/bear" -- vs the ordinary noun 背, bèi, "the
# back [of the body]", correct and untouched elsewhere). 5 occurrences,
# all "背負...的罪孽/背负...的罪孽" or "背負...的痛苦/背负...的痛苦"
# ("bear iniquity/sorrow"). Substituted 背 -> 杯 (bēi, unambiguous, via 杯
# "cup").
BEIFU_WORD = "背負"


def bei1_substitution(text: str, i: int) -> bool:
    """i is the index of a 背 that might start traditional-spelled 背負.
    Returns True if so (substitute 杯 at i), or False to leave it as the
    default (correct everywhere else, both scripts) bèi."""
    return text[i : i + len(BEIFU_WORD)] == BEIFU_WORD


# 嘔吐/呕吐 (ǒutù, "to vomit" -- vs the ordinary verb 吐, tǔ, "to spit/
# reveal", correct and untouched elsewhere). 4 occurrences, all "就必嘔吐
# 出來"/"就必呕吐出来" and similar ("shall vomit it up"). Substituted
# 吐 -> 兔 (tù, unambiguous, via 兔子 "rabbit").
OUTU_WORD = "嘔吐"


def tu4_substitution(text: str, i: int) -> bool:
    """i is the index of a 吐 that might start traditional-spelled 嘔吐
    (i.e. immediately preceded by 嘔). Returns True if so (substitute 兔
    at i), or False to leave it as the default (correct everywhere else,
    both scripts) tǔ."""
    return i > 0 and text[i - 1] == "嘔"


# 太監/太监 (tàijiàn, "court eunuch" -- vs the ordinary verb/noun 監, jiān,
# "to supervise"/"prison", correct and untouched elsewhere, e.g.
# 監獄/监狱, 監督/监督, 監管/监管, 監牢/监牢, 監禁/监禁). 44 occurrences,
# zh-hant only -- the same hant-vs-hans dictionary-gap shape as 答應/測度
# etc above: simplified's "太监" phrase entry correctly reads jiàn in
# every one of its own 44 occurrences (confirmed by direct count: 151
# total 監/监 in each script, 44 of them 太監/太监, zero stray mismatches),
# traditional's identical "太監" has no equivalent entry and falls back to
# the dominant jiān. Substituted 監 -> 件 (jiàn, unambiguous, via 一件
# "one item/article").
def jian4_substitution(text: str, i: int) -> bool:
    """i is the index of a 監 that might be the second character of
    traditional-spelled 太監 (i.e. immediately preceded by 太). Returns
    True if so (substitute 件 at i), or False to leave it as the default
    (correct everywhere else, both scripts) jiān."""
    return i > 0 and text[i - 1] == "太"


# 散居 (sànjū, "to live scattered/dispersed" -- vs the ordinary default
# 散, sǎn, "loose/scattered [adjective]/to disperse [intransitive]",
# correct and untouched everywhere else, e.g. 分散/分散, 四散/四散, 散去/
# 散去). 1 occurrence (Esther 3:8, "有一種民散居在王國各省的民中"/"有一种民
# 散居在王国各省的民中", "a certain people scattered abroad ... among the
# people in all the provinces"), wrong in BOTH scripts identically (no
# phrase-dict entry for this verb sense in either).
#
# Same caveat as 難/难 (nan4_substitution's own comment above): an
# exhaustive search of pypinyin's own dictionary for single-reading-only
# sàn characters found no usable candidate -- the only two matches, 俕 and
# 閐, are obscure/essentially-unused CJK characters no real TTS voice has
# in its own pronunciation lexicon, the exact silent-failure risk 難/难's
# own 婻 substitute already demonstrated in production. So instead of a
# single-character homophone, 散居/散居 is substituted together as a whole
# word for a genuine, common, unambiguous Mandarin synonym of the same
# word: 雜居/杂居 (zájū, "to live intermingled/interspersed [among other
# people]") -- a close match for this verse's own sense of a people
# dispersed/intermixed among the other peoples of the provinces.
SANJU_WORD = {"zh-hant": "散居", "zh-hans": "散居"}
SANJU_SYNONYM = {"zh-hant": "雜居", "zh-hans": "杂居"}


def san4_substitution(text: str, i: int, lang: str):
    """i is the index of a 散 that might start 散居 (sàn, "to live
    scattered"). Returns (start, end, synonym) if so, or None to leave it
    as the default (correct everywhere else, both scripts) sǎn."""
    word = SANJU_WORD[lang]
    if text[i : i + len(word)] != word:
        return None
    return i, i + len(word), SANJU_SYNONYM[lang]


# 片子 (piànzi, "a flat/thin piece" -- here, censer plates hammered flat,
# Numbers 16:38) vs the ordinary dominant reading of 片 itself, piàn
# ("slice/thin flat piece/photograph", correct and untouched everywhere
# else -- 80 of 82 occurrences). 1 occurrence (identical word in both
# scripts). This is a pypinyin phrase-dictionary bug, not a real
# heteronym: pypinyin's own dictionary mistakenly gives piān for "片子"
# (and, checked separately, also for 照片 "photograph" -- which doesn't
# occur in this corpus -- so it's the dictionary entry, not this verse,
# that's wrong) even though piānzi is not a real Mandarin word; bare 片
# alone correctly defaults to piàn. Substituted 片 -> 騙/骗 (piàn,
# unambiguous, via 騙/骗 "to deceive").
PIANZI_WORD = "片子"  # identical in both scripts


def pian4_substitution(text: str, i: int) -> bool:
    """i is the index of a 片 that might start 片子 (piàn, "a flat piece",
    wrongly read piān by pypinyin's own phrase dictionary). Returns True if
    so (substitute 騙/骗 at i), or False to leave it as the default
    (correct everywhere else, both scripts) piàn."""
    return text[i : i + len(PIANZI_WORD)] == PIANZI_WORD


# 釘住 (dìngzhù, "to fasten/pin down firmly", Judges 16:14 "用橛子釘住")
# -- vs the ordinary dominant reading of 釘, dīng ("nail [noun]"/"to nail/
# fasten [verb]", correct and untouched elsewhere, e.g. 釘子, 釘十字架,
# 釘在...上, 釘穩/釘牢 -- all confirmed correct as dīng, both in
# pypinyin's own phrase dictionary and in real-world usage). 1 occurrence,
# zh-hant only -- the same hant-vs-hans dictionary-gap shape as 太監/太监
# etc above: simplified's "钉住" phrase entry correctly reads dìng,
# traditional's identical "釘住" has no equivalent entry and falls back to
# the dominant dīng. Substituted 釘 -> 定 (dìng, unambiguous, via 定住
# "to be fixed/held firmly in place" -- itself a real, common word with a
# closely matching sense).
def ding4_substitution(text: str, i: int) -> bool:
    """i is the index of a 釘 that might be followed by 住 (forming
    traditional-spelled 釘住). Returns True if so (substitute 定 at i), or
    False to leave it as the default (correct everywhere else, both
    scripts) dīng."""
    return text[i + 1 : i + 2] == "住"


def mu2_substitution(text: str, i: int, lang: str):
    """i is the index of a 模 that might start 模樣/模样 (mú, "appearance").
    Returns (start, end, synonym) if so, or None to leave it as the
    default (correct everywhere else) mó."""
    word = "模樣" if lang == "zh-hant" else "模样"
    if text[i : i + len(word)] != word:
        return None
    before1 = text[i - 1] if i > 0 else ""
    if before1 == GUI_PRECEDING[lang]:
        return None  # 規模樣式/规模样式, 規模、樣式/规模、样式 -- 規模/规模 + 樣式/样式, not 模樣/模样
    return i, i + len(word), MU2_SYNONYM[lang]


# 舍 (shè, "house/dwelling" -- 舍客勒/舍客勒 "shekel" [128 occurrences],
# 鄰舍/邻舍 "neighbor" [~120], 亞舍拉/亚舍拉 "Asherah" [15], 舍伯那/舍伯那
# "Shebna" [9], 舍下/舍下 "my humble home" [3], 不守舍/不守舍 "distracted,
# lit. soul not guarding the body" [3], 舍伊拉/舍伊拉 "Sheerah"/乌羡舍伊拉
# "Uzzen-sheerah" [2, 1 Chronicles 7:24]) vs 舍/舍 (shě, "to give up/
# abandon" -- 舍己/舍己, 舍命/舍命, 舍棄/舍弃, 施舍/施舍, 舍不得/舍不得,
# etc.). In TRADITIONAL text this character is ALWAYS the shè (house)
# meaning -- the shě (give up) meaning is always spelled with the
# separate character 捨 instead (confirmed: every zh-hant 捨 occurrence,
# 53 of them, is a genuine "give up" context, and every bare 舍 occurrence
# -- 264 of them, aligned-verse check -- is a house/dwelling/
# transliteration one), so pypinyin's wrong shě default for bare zh-hant
# 舍 can simply always be overridden. In SIMPLIFIED text 舍 does double
# duty for both meanings (捨 was merged into it), so needs an actual
# classifier: every shè-meaning compound above is matched explicitly (by
# the trailing/leading character that's unique to it in this corpus --
# none of them coincide with any shě-meaning word here), and everything
# else (the shě words listed above, already read correctly by pypinyin's
# own default) is left untouched. Found via the same hant-vs-hans
# pypinyin comparison method that found 耶和華/耶穌, but unlike that
# find, this bug also affects zh-hans itself for the shè-meaning words --
# there's no single simplified dictionary entry missing, just several
# uncommon/Biblical-register shè compounds pypinyin's phrase dictionary
# doesn't recognize, so it falls back to the character's dominant shě
# reading for each of them individually. Substituted with 社 (shè,
# unambiguous, single-reading, common via 社會/社会 "society"), identical
# in both scripts.
SHE4_TRAILING = {"伯", "客", "下", "伊"}  # 舍伯那, 舍客勒, 舍下, 舍伊拉/乌羡舍伊拉


def she4_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of 舍. True for the "shè" reading (house/dwelling/
    transliteration -- see comment above), False to leave it as the
    default "shě" (to give up). Always True in zh-hant; a context
    classifier in zh-hans."""
    if lang == "zh-hant":
        return True
    before1 = text[i - 1] if i > 0 else ""
    after1 = text[i + 1] if i + 1 < len(text) else ""
    if after1 in SHE4_TRAILING:
        return True
    if before1 in ("邻", "守"):
        return True
    if before1 == "亚" and after1 == "拉":
        return True
    return False


# 卷 (juàn, "a volume/scroll" -- 書卷/书卷 "scroll" [35], 古卷/古卷 "ancient
# manuscript/textual variant" [69], 經卷/经卷 "scripture scroll", 案卷/案卷
# "records", 一卷/一卷 "a volume", 皮卷/皮卷 "leather scroll", 按卷上/按卷上
# [Zechariah 5:3] and 前卷上/前卷上 [Jeremiah 18:32] "[what is written] on
# the scroll") vs 卷/卷 (juǎn, "to roll/curl" -- 捲起/卷起 "rolled up",
# 捲刃/卷刃 "the blade curls/dulls", etc). In TRADITIONAL text this is the
# same split as 舍/捨 and 干/幹 above: the juǎn meaning is always spelled
# with the separate character 捲 instead (confirmed: every zh-hant 捲
# occurrence, 10 of them, is a genuine "roll" verb, and every bare 卷
# occurrence, exhaustively checked, is a volume/scroll noun), so the fix
# there is unconditional. In SIMPLIFIED text 卷 does double duty (捲merged
# into it): 書卷/一卷/經卷/案卷/皮卷 are already read correctly (juàn) by
# pypinyin's own phrase dictionary and left untouched; only 古卷 (its
# single biggest source, 69 of this fix's occurrences) and the two rarer
# "X卷上" phrases default wrong and need the override. Substituted with 眷
# (juàn, unambiguous, single-reading, common via 眷顧/眷顾 "to show
# favor").
JUAN4_HANS_LEADING = {"古", "按", "前"}


def juan4_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of 卷. True for the "juàn" reading (volume/scroll),
    False to leave it as the default "juǎn" (to roll). Always True in
    zh-hant; a context classifier in zh-hans."""
    if lang == "zh-hant":
        return True
    before1 = text[i - 1] if i > 0 else ""
    if before1 == "古":
        return True
    if before1 in ("按", "前") and i + 1 < len(text) and text[i + 1] == "上":
        return True
    return False


# 供 (gòng, "to serve/hold a post" -- 供職/供职 "to serve in office" [32
# occurrences], or "an offering" -- 供獻/供献 "an offering" [9]) vs 供
# (gōng, "to supply/provide" -- the dominant default, 供給/供给, 供應/供应,
# etc.). Found via the hant-vs-hans pypinyin comparison method: zh-hans's
# own 供职/供献 are already correctly gòng by pypinyin's phrase dictionary,
# but zh-hant has no equivalent entry for either traditional spelling, so
# both fall back to the default gōng -- zh-hant-only, the same shape as
# 耶和華/答應 above. Substituted with 共 (gòng, unambiguous, single-
# reading, common via 一共 "altogether"), identical in both scripts.
GONG4_TRAILING = {"職", "獻"}


def gong4_substitution(text: str, i: int) -> bool:
    """i is the index of a 供 that might start traditional-spelled 供職 or
    供獻. Returns True if so (substitute 共 at i), or False to leave it as
    the default (correct everywhere else, both scripts) gōng."""
    return i + 1 < len(text) and text[i + 1] in GONG4_TRAILING


# 少壯/少壮 (shàozhuàng, "young and vigorous" -- always describing a young
# lion in this corpus, e.g. Amos 3:4, Ezekiel 19's "少壯獅子/少壮狮子"
# "young lion"). 26 occurrences, zh-hant-only bug (zh-hans's 少壮 is
# already correctly shào by its phrase dictionary; zh-hant has no
# equivalent entry, falling back to the dominant default shǎo, "few/
# little" -- the same shape as 供職/供獻 above). Substituted with 紹/绍
# (shào, unambiguous, single-reading, common via 介紹/介绍 "to
# introduce").
SHAO4_WORD = {"zh-hant": "少壯", "zh-hans": "少壮"}


def shao4_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 少 that might start 少壯/少壮 (TRADITIONAL
    spelling only -- zh-hans is already correct, so this never fires
    there). Returns True if so (substitute 紹/绍 at i), or False to leave
    it as the default (correct everywhere else, both scripts) shǎo."""
    return lang == "zh-hant" and text[i : i + 2] == SHAO4_WORD[lang]


# 更換/更换 (gēnghuàn, "to change/replace") -- 10 occurrences, zh-hant-only
# bug (zh-hans's 更换 is already correctly gēng by its phrase dictionary;
# zh-hant has no equivalent entry, falling back to the dominant default
# gèng, "more/further" -- the same shape as 少壯/供職 above). Substituted
# with 耕 (gēng, unambiguous, single-reading, common via 耕種/耕种 "to
# cultivate"), identical in both scripts.
GENGHUAN_WORD = "更換"  # TRADITIONAL only -- zh-hans is already correct


def geng1_substitution(text: str, i: int) -> bool:
    """i is the index of a 更 that might start traditional-spelled 更換.
    Returns True if so (substitute 耕 at i), or False to leave it as the
    default (correct everywhere else, both scripts) gèng."""
    return text[i : i + len(GENGHUAN_WORD)] == GENGHUAN_WORD


# 無干/无干 (wúgān, "unrelated/none of one's business" -- also 相干/相干
# "relevant", 干犯/干犯 "to transgress", all genuinely gān, left untouched
# since already correct). 無干 specifically, 10 occurrences, is a
# zh-hant-only bug: zh-hans's own 无干 is already correctly gān by its
# phrase dictionary; zh-hant has no equivalent entry, falling back to
# gàn. (This 干 is itself the "shield/to concern" character, distinct
# from 乾, "dry", and 幹, "to do/trunk" -- both always spelled separately
# in this corpus, confirmed exhaustively: 221 occurrences of 乾, all
# genuine "dry"; 7 of 幹, all genuine "to do". Those other proper-name-
# adjacent bare-干 contexts this same search turned up, like 亞干/亚干
# "Achan" and 隱干寧/隐干宁 "En-gannim", are transliterations without a
# clear correct convention either way and are left alone, the same
# reasoning as 哈達/哈达 above.) Substituted with 甘 (gān, unambiguous,
# single-reading, common via 甘心 "willing"), identical in both scripts.
WUGAN_WORD = "無干"  # TRADITIONAL only -- zh-hans is already correct


def gan1_substitution(text: str, i: int) -> bool:
    """i is the index of a 干 that might be the second character of
    traditional-spelled 無干 (i.e. immediately preceded by 無). Returns
    True if so (substitute 甘 at i), or False to leave it as the default
    (correct everywhere else, both scripts) gàn."""
    return i > 0 and text[i - 1 : i + 1] == WUGAN_WORD


# 干 again, but SIMPLIFIED only this time -- a reader reported 干 "still
# doesn't sound right" in places even after the 乾/gan1c fix below shipped,
# and it turns out zh-hans's own 干 had never been classified at all: the
# gan1_substitution fix just above, and gan_char's own setup further down,
# only ever fire for zh-hant (see gan_char's own comment). The traditional
# text spells three genuinely different characters/readings with 干/幹/
# 榦/乾, and all three collapse onto this one simplified glyph: 乾 (gān,
# "dry", already handled separately for zh-hant by gan1c_substitution
# below), 干 itself (gān, "shield"/"to concern" -- 相干/無干/干犯/干戈,
# already handled above), and 幹/榦 (gàn, "trunk/stem/talent/to do" --
# 才幹 "talent", 枝幹 "bough", 榦 "the shaft of the lampstand"). A full
# sweep of every zh-hans occurrence (341, same load_book_chapters
# concatenation as every other sweep in this file) found the overwhelming
# majority, 299, are genuinely gān and were defaulting wrong to gàn: every
# "dry" compound 乾 covers in zh-hant (枯干/干地/干旱/干渴/干净/干瘪/干涸/干
# 燥/干热/干草/干粮/干焦/干裂, 水/河/海/地...干了, 擦干/烧干/喝干/踏干/流干,
# etc.) plus two archaic idioms that turned out, on checking zh-hant's own
# identically-spelled-with-干 text, to be the same "concern" sense as 干
# 犯/相干/無干 rather than any "trunk" sense: 不肯干休 (甘休's own archaic
# variant, Proverbs 6:35) and 致干忿怒 ("incur wrath", parallel to 干犯,
# Proverbs 11:23).
#
# Only 42 occurrences are genuinely gàn or an ambiguous transliteration,
# and are already read correctly (gàn) by pypinyin's own default -- left
# untouched below, NOT substituted: 才干 ("talent", Matthew 25:15, 1),
# 枝干 ("bough/trunk", Ezekiel 17:6 x2 and 31:3 x2, 5), the lampstand's
# "座、干、杯、球、花" parts listing (幹's own TRADITIONAL-only variant
# 榦, "shaft" -- Exodus 25:31, 37:17, 2), and one bare standalone
# occurrence meaning "stock/stump" (Job 14:8, "其根...在地里，干也死在土
# 中", parallel to 根 "root" -- 幹's own spelling there too, 1). Also left
# untouched, same reasoning as gan1_substitution's own 亞干/隱干寧 comment
# above: every transliteration/proper-name occurrence (亚干 "Achan" x17,
# 隐干宁 "En-gannim" x3, 米母干 "Memucan" x3, 约干 x1, 雅干 x1, 玛拉干 x1,
# 亚斯利干 x3, 弗勒干 x1, 干大基 "Candace" x1, 干尼人 "Cuneans" x1,
# 哈撒哈提干 "Hazar-hatticon" x1 -- 34 total) -- these are ambiguous
# transliterations with no clear correct convention either way, and
# zh-hant already leaves them exactly this same way (defaulting to
# whatever pypinyin gives, via this same "never classified" mechanism --
# this fix doesn't change that for either script). Substituted with 甘
# (gān, unambiguous, single-reading), the same character gan1_substitution
# already uses above for 無干/无干's own gān fix, identical in both
# scripts.
GAN1_HANS_EXCLUDE = [
    # genuinely gàn, already correct by pypinyin's own default -- do NOT substitute
    ("才干", 1), ("枝干", 1), ("座和干", 2), ("干也死在土中", 0),
    # transliterations/proper names -- left ambiguous, same as zh-hant's own 亞干 etc.
    ("亚干", 1), ("隐干宁", 1), ("米母干", 2), ("约干", 1), ("雅干", 1),
    ("玛拉干", 2), ("亚斯利干", 3), ("弗勒干", 2), ("干大基", 0),
    ("干尼人", 0), ("哈撒哈提干", 4),
]


def gan1_hans_substitution(text: str, i: int) -> bool:
    """i is the index of a 干 in SIMPLIFIED text. Returns False (leave as
    the default, already-correct gàn) for the enumerated genuinely-gàn
    words and proper-name transliterations above; True (substitute 甘,
    gān) otherwise -- overwhelmingly the dominant reading here, the same
    "dry" and "shield/to concern" senses zh-hant already gets right via
    乾 and gan1_substitution's own 無干 fix."""
    for word, offset in GAN1_HANS_EXCLUDE:
        start = i - offset
        if start >= 0 and text[start : start + len(word)] == word:
            return False
    return True


# 乾 (gān, "dry/dried up/clean" -- the only reading attested anywhere in
# this corpus, 221 occurrences: 乾淨, 枯乾, 乾旱, 乾渴, 乾地, 乾草, 乾糧,
# 乾瘦, 乾涸, 乾燥, etc.) vs 乾 (qián, the Qian trigram/"heaven", as in
# 乾坤) -- pypinyin's own bare default for this character is qián, wrong
# for every one of those 221 occurrences; the corpus never uses the qián
# sense at all (no 乾坤/乾卦/乾象 anywhere, checked directly). TRADITIONAL
# only: this exact character never appears in the simplified text at all
# (confirmed 0 occurrences) -- zh-hans spells this same "dry" sense with
# 干 instead, already handled by gan1_substitution just above (both
# substitute the same 甘). Unconditional, same reasoning as 甚麼's shén
# fix and others here: there's only one reading ever used, so nothing to
# disambiguate.
def gan1c_substitution(text: str, i: int) -> bool:
    """i is the index of 乾. Always gān in this corpus (the rarer qián
    sense never occurs), so always returns True."""
    return True


# 藉 (jiè, "by means of/through" -- 藉X/藉著X, "through X [did Y]", X
# almost always a person: 藉摩西/藉著摩西 "through Moses", 藉先知/藉著先
# 知 "through the prophets", 藉祂僕人/藉著祂僕人 "through His servant",
# 藉耶穌基督/藉著耶穌基督 "through Jesus Christ", etc. -- found via a
# systematic high-frequency-character scan, same method as 耶和華/好 and
# others) vs 藉 (jí, "disorderly/in a mess", as in 狼藉 "in a complete
# mess") -- pypinyin's own phrase dictionary defaults this character to
# jí almost everywhere, even in this overwhelmingly common "through"
# construction; the corpus never uses the jí sense at all (no 狼藉/藉田/
# 枕藉/蘊藉/杯盤狼藉/憑藉/慰藉 anywhere, checked directly). Checked every
# single one of the 284 occurrences in zh-hant and 281 in zh-hans
# individually (both scripts spell this identically, no simplification) --
# all 565 are genuinely jiè, not one is jí. Unconditional, same reasoning
# as 乾's gān fix just above: only one reading is ever used here, so
# there's nothing to disambiguate. Substituted with 戒 (jiè, unambiguous,
# single-reading, common via 戒指/戒律), distinct from 介 (already used
# elsewhere in this file for a different jiè-reading character, 結/结).
def jie4b_substitution(text: str, i: int) -> bool:
    """i is the index of 藉. Always jiè in this corpus (the rarer jí
    sense never occurs), so always returns True."""
    return True


# 伺 (cì, "to wait upon/serve," as in 伺候 -- 44 of 45 occurrences) vs 伺
# (sì, "to watch for/spy on," as in 窺伺/窥伺 -- found via the bigram-
# comparison variant of the hant/hans scan: 窺伺/窥伺 "to watch for an
# opportunity against" is the corpus's only sì-sense occurrence
# (Jeremiah 5:6, "要在城外窺伺他們"/"要在城外窥伺他们", "lay wait... in
# the streets"), and it's a traditional-only gap -- zh-hans's own 窥伺
# already reads sì correctly, zh-hant's 窺伺 defaults wrong to cì.
# Substituted with 祀 (sì, unambiguous, single-reading), already used
# elsewhere in this file for 似's own sì fix.
SI4B_WORD = "窺伺"  # TRADITIONAL only -- zh-hans's own 窥伺 is already correct


def si4b_substitution(text: str, i: int) -> bool:
    """i is the index of a 伺 that might be the second character of
    traditional-spelled 窺伺. Returns True if so (substitute 祀 at i), or
    False to leave it as the default (correct everywhere else) cì."""
    return i > 0 and text[i - 1 : i + 1] == SI4B_WORD


# 好 (hǎo, "good" -- the overwhelmingly dominant default) vs 好 (hào, "to
# be fond of/delight in"). Found via the same systematic hant/hans
# pypinyin comparison as 耶和華/耶穌 and the others above, but this one
# turned out NOT to be a traditional-only gap -- tested directly, both
# scripts' own phrase dictionaries default wrong to hǎo for every
# compound below alike: 好宴樂/好宴乐 ("given to feasting", 1 Timothy
# 5:6, Isaiah 3:8, James 5:5), 好譏誚/好讥诮 ("given to mockery", 2 Peter
# 3:3, Jude 1:18, Proverbs 3:34), 好爭競/好争竞 ("contentious", Proverbs
# 26:21), 好爭戰/好争战 ("delighting in war", Psalm 68:30), and most of
# 好酒 ("fond of wine/a winebibber", Deuteronomy 21:20, Joel 1:5, Luke
# 7:34, Matthew 11:19, Proverbs 21:17, Proverbs 23:21). 好管閒事/好管闲事
# ("meddlesome", 1 Peter 4:15, 1 Timothy 5:13) IS a traditional-only gap
# like the others above (zh-hans's own phrase dictionary already gets it
# right) -- included here anyway since substituting the already-correct
# zh-hans reading with the same hào-reading character is a harmless no-op
# there. 好色 ("lustful", Romans 13:13) is already correctly hào in both
# scripts' own dictionaries and needs no override, left out below.
#
# 好酒 has exactly one genuine hǎo exception in this corpus: John 2:10,
# the wedding at Cana ("thou hast kept the good wine until now"), where
# it appears twice in the same verse, both times immediately preceded by
# 擺上/摆上 ("to set out/serve") or 倒把 ("to pour out") -- guarded against
# below, the same shape as 模樣/模样's own 規/规 guard above. Every other
# 好酒 occurrence was hand-checked and is genuinely the "fond of/given to"
# sense (parallel to 貪食/贪食 "gluttonous", or to 酒醉的人/酒醉的人
# "drunkards" in Joel 1:5). 好學/好学 was also checked (Deuteronomy
# 17:19, "好學習敬畏耶和華"/"好学习敬畏耶和华") and is NOT this bug: that
# 好 means "so that" (modifying "learn to fear the LORD"), not "fond of
# learning" -- left untouched, not included in the list below.
#
# 好惡/好恶 (Micah 3:2, "hate the good, and love the evil") added in a
# follow-up pass -- "to love evil", the verb-object "fond of" sense,
# same shape as 好宴樂/好爭競 etc. above, not the purpose-clause "so
# that" sense 好學/好学 was correctly excluded for. See classify_e's own
# comment on this same verse for the companion 惡/恶 fix it needed too.
#
# 19 occurrences total. Substituted with 昊 (hào -- unambiguous,
# single-reading, common via 昊天 "the vast heaven"), identical in both
# scripts.
HAO4_TRAILING = {
    "zh-hant": ["好宴樂", "好譏誚", "好爭競", "好爭戰", "好管閒事", "好惡"],
    "zh-hans": ["好宴乐", "好讥诮", "好争竞", "好争战", "好管闲事", "好恶"],
}
HAOJIU_WORD = "好酒"  # identical in both scripts
# John 2:10's wedding at Cana -- the one genuine hǎo ("good wine") case.
HAOJIU_EXCLUDE_PRECEDING = ["擺上", "摆上", "倒把"]


def hao4_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 好 that might start one of the fixed hào
    phrases above, or 好酒 outside its one hǎo exception (John 2:10).
    Returns True if so (substitute 昊 at i), or False to leave it as the
    default (correct everywhere else) hǎo."""
    for w in HAO4_TRAILING[lang]:
        if text[i : i + len(w)] == w:
            return True
    if text[i : i + len(HAOJIU_WORD)] == HAOJIU_WORD:
        return text[i - 2 : i] not in HAOJIU_EXCLUDE_PRECEDING
    return False


# 蒙著/蒙着 (méngzhe, "covering" -- 蒙 "to cover", méng, correct and the
# dominant default everywhere else: 蒙召/蒙恩/蒙福/蒙塵/蒙住/蒙蔽/启蒙/蒙古
# were all checked directly and are already correct in both scripts, left
# untouched). This one is the mirror image of every other bug this
# session: a SIMPLIFIED-only gap, not traditional. Traditional "蒙著"
# reads correctly (méng + zhù, 著 itself read as a separate, correct
# zhù here); simplified "蒙着" mis-segments as a different, unrelated
# word pypinyin's dictionary does know (著/着 misread as zháo, dragging
# 蒙 down to its own "to deceive/dazed" reading, mēng, with it) -- zh-hant
# needs no fix. 16 occurrences across 15 verses (1 Corinthians 11:6 has
# two), all genuinely "covering" something (a head, a face, eyes, lips):
# 1 Corinthians 11:4-7, 11:13, 2 Samuel 19:4, Esther 6:12, Mark 14:65,
# Luke 22:64, Ezekiel 24:17, 24:22, Leviticus 13:45, Song of Solomon 1:7,
# Genesis 38:14-15. Substituted with 檬 (méng -- unambiguous,
# single-reading, common via 檸檬/柠檬 "lemon"), identical in both
# scripts.
MENGZHE_WORD = {"zh-hant": "蒙著", "zh-hans": "蒙着"}


def meng2_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 蒙 that might start simplified-spelled 蒙着
    (TRADITIONAL spelling already reads correctly -- see comment above
    for why this never needs to fire there). Returns True if so
    (substitute 檬 at i), or False to leave it as the default (correct
    everywhere else, both scripts) méng."""
    return lang == "zh-hans" and text[i : i + len(MENGZHE_WORD[lang])] == MENGZHE_WORD[lang]


# 彷 (fǎng, "as if/seems like" -- 彷彿, the only sense this corpus ever
# uses this character for: all 60 occurrences checked directly, every one
# is either 彷彿 or the one-off 相彷 (Jeremiah 36:32, a variant spelling of
# 相仿 "similar/alike"). pypinyin's own default for bare 彷 is páng (from
# 彷徨 "to hesitate/pace back and forth", which never occurs anywhere in
# this corpus) -- wrong every single time here, so no context check is
# needed, just an unconditional substitution. TRADITIONAL only: zh-hans
# spells this word 仿佛/仿佛 with a different character (仿) that already
# reads fǎng correctly and never collides with this one. Substituted with
# 舫 (fǎng, "a houseboat/barge" -- unambiguous, single-reading).
FANG3_CHAR = "彷"  # TRADITIONAL only -- zh-hans spells 彷彿 as 仿佛, a different character that never matches here


def fang3_substitution(text: str, i: int) -> bool:
    """i is the index of a 彷 (traditional only). Always True: every
    occurrence in this corpus is 彷彿/相彷, never this character's own
    default páng reading (彷徨, which never occurs here)."""
    return True


# 沒/没 (mò, "to submerge/sink/vanish" -- 淹沒/淹没, 滅沒/灭没, 消沒/消没,
# 沖沒/冲没, 辱沒/辱没, 沒藥/没药 "myrrh") vs 沒/没 (méi, "not/haven't" --
# the overwhelming default: 沒有/没有 alone is 1,762 of 1,846 occurrences
# in the traditional text). Found via the usual hant/hans pypinyin
# comparison, but turned out to be a mix: 沒藥/没药, 淹沒/淹没, and 辱沒/
# 辱没 are traditional-only gaps (zh-hans's own dictionary already gets
# them right); 滅沒/灭没 and 消沒/消没 and 沖沒/冲没 default wrong to méi in
# BOTH scripts alike, tested directly. Every non-méi occurrence was found
# by checking what follows 沒/没 across the whole corpus: 1,762 are 有
# ("have", méi), 17 are 藥/药 ("myrrh", mò), and the remaining 67 are one
# of the five verb-leading mò compounds below or a handful of genuine méi
# idioms that happen to not be followed by 有 (沒受/没受 "have not
# received", 沒嘗/没尝 "have not tasted" x2, 沒得/没得 "did not get", 沒記/
# 没记 "not recorded", 沒忘/没忘 "haven't forgotten", 沒兒子/没儿子 "had no
# sons") -- all checked directly and correctly excluded below by requiring
# one of the five specific preceding verb characters. Substituted with 沫
# (mò, "foam/froth" -- unambiguous, single-reading, already used elsewhere
# in this corpus), identical in both scripts.
MO4C_CHAR = "沒"  # zh-hant; zh-hans spells this "没" -- see classify_mo4c's own lang handling
MO4C_PRECEDING = {
    "zh-hant": ["淹", "滅", "消", "沖", "辱"],
    "zh-hans": ["淹", "灭", "消", "冲", "辱"],
}
MOYAO_WORD = {"zh-hant": "沒藥", "zh-hans": "没药"}


def classify_mo4c(text: str, i: int, lang: str) -> bool:
    """i is the index of a 沒/没 that might be mò (one of the five
    verb-leading compounds, or 沒藥/没药 "myrrh"). Returns True if so
    (substitute 沫 at i), or False to leave it as the default (correct
    for every other occurrence, overwhelmingly méi "not/haven't") méi."""
    before1 = text[i - 1] if i > 0 else ""
    if before1 in MO4C_PRECEDING[lang]:
        return True
    return text[i : i + len(MOYAO_WORD[lang])] == MOYAO_WORD[lang]


# 調/调 (tiáo, "to mix/blend/adjust" -- 調和/调和, 調羹/调羹 "spoon", 調油/
# 调油 "mixed with oil", 調酒/调酒, 調勻/调匀, 調做/调做, 調濃/调浓, and the
# one-off 調給/调给 in Revelation 18:6 "調給他喝"/"调给他喝", "mix [it] for
# him to drink") vs 調/调 (diào, "tune/mode" -- 調用/调用 in the Psalm
# superscriptions' "set to the tune of...", 18 occurrences; "to transfer/
# summon/dispatch" -- 調動/调动, 調來/调来; "to turn/redirect" -- 調轉/调转
# -- all four correctly default to diào already and are left untouched).
# Found via the hant/hans comparison; turned out to be a mix like 沒/没
# above: 調和/调和, 調羹/调羹, and 調勻/调匀 are traditional-only gaps
# (zh-hans already correct); 調油/调油, 調酒/调酒, 調做/调做, 調濃/调浓, and
# 調給/调给 default wrong to diào in BOTH scripts, tested directly. 72 of
# 96 total occurrences are one of the mixing-sense compounds below;
# checked every single one of the other 24 directly and confirmed they're
# genuinely the correctly-defaulted diào sense. Substituted with 條/条
# (tiáo -- the common measure word, as in 一條/一条 "one [long thing]"; its
# own dictionary lists an archaic secondary tiāo reading that pypinyin
# never actually assigns in real sentence context, and this exact
# character already appears correctly 49 times elsewhere in this very
# corpus as that measure word, unlike every other single-reading-only
# literary character used as a substitute elsewhere in this file).
TIAO2_CHAR = {"zh-hant": "調", "zh-hans": "调"}
TIAO2_LEADING = {
    "zh-hant": ["調和", "調羹", "調油", "調酒", "調勻", "調做", "調濃", "調給"],
    "zh-hans": ["调和", "调羹", "调油", "调酒", "调匀", "调做", "调浓", "调给"],
}


def classify_tiao2(text: str, i: int, lang: str) -> bool:
    """i is the index of a 調/调 that might start one of the mixing-sense
    compounds above. Returns True if so (substitute 條/条 at i), or False
    to leave it as the default (correct for 調用/调用, 調動/调动, 調來/
    调来, 調轉/调转) diào."""
    for w in TIAO2_LEADING[lang]:
        if text[i : i + len(w)] == w:
            return True
    return False


# 彈/弹 (tán, "to pluck/play [a string instrument]/flick/sprinkle" --
# 彈琴/弹琴 "to play the harp/lyre", and the ceremonial "彈血/弹血... 七次"
# sprinkling-blood construction throughout Leviticus, both the same root
# sense as 彈指/弹指 "a flick/snap of the fingers") vs 彈/弹 (dàn, "pellet/
# bullet/projectile" -- 彈石/弹石 "sling-stones", Job 41:28 and Zechariah
# 9:15, the ONLY two occurrences of this character in the whole corpus
# that are genuinely this noun sense). Found via the hant/hans
# comparison, but turned out to need checking in both directions: 彈琴/
# 弹琴 itself already reads tán correctly in zh-hans (a traditional-only
# gap there), but every other tán-sense use -- 彈血/弹血, 彈在/弹在, 彈了/
# 弹了, 彈得/弹得 (continuing a 彈琴/弹琴 sentence), 彈壓/弹压 ("to
# suppress/keep order", 2 Kings 7:17) -- defaults wrong to dàn in BOTH
# scripts alike, tested directly. 59 of 61 occurrences are tán; checked
# both remaining ones directly and confirmed 彈石/弹石 is genuinely the
# dàn "sling-stone" sense, the only exception. Substituted with 譚/谭
# (tán, a common surname -- unambiguous, single-reading, not otherwise
# used anywhere in this corpus).
TAN2_CHAR = {"zh-hant": "彈", "zh-hans": "弹"}
DAN4SHI_WORD = {"zh-hant": "彈石", "zh-hans": "弹石"}


def classify_tan2(text: str, i: int, lang: str) -> bool:
    """i is the index of a 彈/弹. Returns True (substitute 譚/谭 at i) for
    every occurrence except 彈石/弹石 ("sling-stones", Job 41:28 and
    Zechariah 9:15), the one genuine dàn exception, left at the default."""
    return text[i : i + len(DAN4SHI_WORD[lang])] != DAN4SHI_WORD[lang]


# 稱 (chèn, "to fit/match/suit" -- 相稱, "fitting/matching", 8
# occurrences) vs 稱 (chēng, "to call/name/weigh" -- the overwhelming
# default: 稱為, 稱呼, 稱讚, 名稱, 稱他為, etc.). TRADITIONAL only: zh-hans's
# own 相称 already reads chèn correctly, tested directly, so this never
# needs to fire there. "稱一稱"/"平稱一稱" (Job 6:2, 2 Samuel 14:26, "to
# weigh [something] on a scale") was checked and is NOT this bug -- 稱
# used as the verb "to weigh" is genuinely chēng (pypinyin's own
# dictionary for this character doesn't even model the historical "chèng"
# reading for the scale instrument itself, now almost always written 秤
# instead), so these are already correctly left at the default. Every
# other chèn-reading compound (稱職/称职 "competent", 對稱/对称 "symmetric")
# was checked and never occurs in this corpus. Substituted with 襯/衬
# (chèn, "to line/contrast" -- unambiguous, single-reading).
CHEN4_CHAR = "稱"  # TRADITIONAL only -- see classify_chen4's own comment
XIANGCHEN_WORD = "相稱"  # TRADITIONAL only, identical reasoning


def classify_chen4(text: str, i: int) -> bool:
    """i is the index of a 稱 (traditional only) -- the TRAILING character
    of 相稱 ("fitting/matching"). Returns True if it ends 相稱, or False to
    leave it as the default (correct everywhere else) chēng."""
    start = i - len(XIANGCHEN_WORD) + 1
    return start >= 0 and text[start : i + 1] == XIANGCHEN_WORD


# 仔 (zǐ, "careful/detailed" -- 仔細, the only sense this corpus ever uses
# this character for: all 5 occurrences checked directly, every one is
# 仔細) vs 仔 (zǎi, "young animal/to raise" -- not attested anywhere in
# this corpus). TRADITIONAL only: zh-hans's own 仔细 already reads zǐ
# correctly, tested directly, so this never needs to fire there.
# Identical character in both scripts (unlike most of the other fixes in
# this file), but the substitution only ever needs to run on the
# traditional side. Substituted with 籽 (zǐ, "seed" -- unambiguous,
# single-reading, avoiding 子 itself, whose own toneless "zi" reading is
# the same unresolved neutral-tone-forcing problem as the already-deferred
# 子孫/長子 case elsewhere in this file).
ZI3_CHAR = "仔"  # TRADITIONAL only -- see zi3_substitution's own comment
ZIXI_WORD = "仔細"  # TRADITIONAL only, identical reasoning


def zi3_substitution(text: str, i: int) -> bool:
    """i is the index of a 仔 (traditional only). Always True: every
    occurrence in this corpus is 仔細, never this character's own default
    zǎi reading (not attested here at all)."""
    return text[i : i + len(ZIXI_WORD)] == ZIXI_WORD


# 肚 (dù, "belly/stomach" -- 肚腹, dozens of occurrences, by far the
# dominant correct reading throughout this corpus) vs its own dǔ reading
# ("tripe", a food-specific sense, e.g. 牛肚 "beef tripe" -- not attested
# here). SIMPLIFIED-only, single-verse bug, found by the hant/hans
# comparison: Matthew 12:40's "魚肚腹"/"鱼肚腹" ("the fish's belly") is
# the only occurrence in this whole corpus where 肚腹 is immediately
# preceded by 魚/鱼, rather than the ordinary 的/他的/你的 etc. --
# zh-hans's pypinyin dictionary has an entry for 鱼肚 ("fish maw", a
# dried-swim-bladder delicacy, genuinely dǔ) that greedily matches the
# first two characters and drags 肚 down to that reading, even though
# the actual word here is 肚腹 ("belly"), with 魚/鱼 merely saying whose
# belly it is -- not a "fish maw" compound at all. Confirmed every other
# 肚腹 occurrence in this corpus (over 30) already reads dù correctly in
# both scripts; traditional's dictionary has no "魚肚" entry and already
# reads this one correctly too, so the fix is zh-hans only.
YUDUFU_WORD = {"zh-hans": "鱼肚腹"}


def du4_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 肚 that might be Matthew 12:40's "鱼肚腹"
    (simplified only -- see the comment above)."""
    return lang == "zh-hans" and text[i - 1 : i + 2] == YUDUFU_WORD["zh-hans"]


# 鉈/铊 (tuó, "a weight," as on a steelyard or plumb line -- 線鉈/线铊,
# "plumb line," 通"陀"/"坨") vs each script's own dominant single-character
# default for this rare character -- traditional's own bare default is
# shī (unrelated), simplified's is tā ("thallium," the chemistry term) --
# neither script has a phrase-dictionary entry for this archaic
# plumb-line sense, so both default wrong, just to different wrong
# readings. All 4 occurrences in each script checked directly (2 Kings
# 21:13, Zechariah 4:10, Isaiah 28:17, Isaiah 34:11) -- every one is this
# same fixed "線鉈"/"线铊" compound, no other sense attested. tuó is a
# real alternate reading pypinyin's own dictionary already lists for
# both characters, just never chosen by the bare-character/phrase
# lookup. Substituted with 陀 (tuó, unambiguous single reading, common
# via 陀螺 -- and coincidentally also a real alternate spelling of this
# exact word, 線陀/线陀, so this is barely a substitution in meaning).
TUO2_CHAR = {"zh-hant": "鉈", "zh-hans": "铊"}
XIANTUO2_WORD = {"zh-hant": "線鉈", "zh-hans": "线铊"}


def tuo2_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 鉈/铊. True for every occurrence in this
    corpus, which is always "線鉈"/"线铊" (immediately preceded by
    線/线) -- see the comment above."""
    return i > 0 and text[i - 1 : i + 1] == XIANTUO2_WORD[lang]


# 剝/剥 (bō, "to strip/flay/peel off" -- the literary/written reading,
# correct for all 26 occurrences of this character in this corpus,
# including every other 剝皮/剥皮 ("to strip/flay skin") in both
# scripts) vs bāo, a colloquial reading this character's own default
# single-syllable-object habit takes before a monosyllabic noun (as in
# spoken 剥皮 "to peel [a piece of fruit]", 剥豆 "to shell beans") --
# genuinely common in everyday speech, but this corpus is entirely
# formal/literary register throughout, matching the bō reading its own
# other 24 occurrences (剝奪/剥夺, 剝衣/剥衣, etc.) and this same word's
# own traditional "剝皮" (already bō) all confirm. SIMPLIFIED only:
# traditional's "剝皮" already reads correctly; simplified's pypinyin
# dictionary has a specific "剥皮" phrase entry forcing the colloquial
# bāo reading, found at this corpus's only 2 occurrences of exactly
# this 2-character sequence (Micah 3:2's "从人身上剥皮", skinning people
# alive as judgment imagery, and 2 Chronicles 35:11's "利未人剥皮",
# Levites flaying the Passover sacrifices) -- both checked directly,
# neither is casual fruit-peeling. Substituted with 玻 (bō, unambiguous
# single reading, common via 玻璃 "glass").
BAOPI_WORD = "剥皮"  # SIMPLIFIED only -- see bo1_substitution's own comment


def bo1_substitution(text: str, i: int) -> bool:
    """i is the index of a 剥 (simplified only). True for "剥皮"
    specifically -- see the comment above."""
    return text[i : i + len(BAOPI_WORD)] == BAOPI_WORD


# 把 (bǎ, the ordinary direct-object-marker/"to take X and..." particle
# -- by far this corpus's dominant reading for this extremely common
# character, correct virtually everywhere) vs a rare bà reading (used in
# a handful of colloquial nouns like 印把子/话把儿, "handle/something to
# talk about" -- not the grammatical particle sense at all, and not
# otherwise attested in this corpus). SIMPLIFIED-only, single-verse bug:
# Psalm 9:13's "你是從死門把我提拔起來的"/"你是从死门把我提拔起来的" ("thou
# that liftest me up from the gates of death") reads correctly in
# traditional but defaults to bà in simplified -- an isolated pypinyin
# dictionary/segmentation quirk on this exact character sequence, not
# attested at any other of this character's many occurrences in this
# corpus. Substituted with 靶 (bǎ, "target" -- common via 打靶/靶心; lists
# a rare secondary bà reading of its own in pypinyin's dictionary, but
# that reading is essentially unused in real speech, unlike every other
# substitute in this file -- the cleanest option found for this single,
# low-stakes verse).
BA3_ONEOFF = {"zh-hans": "从死门把"}


def ba3_substitution(text: str, i: int, lang: str) -> bool:
    """i is the index of a 把 that might be Psalm 9:13's "从死门把我"
    (simplified only -- see the comment above)."""
    return lang == "zh-hans" and text[i - 3 : i + 1] == BA3_ONEOFF["zh-hans"]


# 了 (le, the verb-completion/aspect particle -- by far the dominant
# correct reading for this extremely common character, left to its own
# default virtually everywhere) vs 了結 (liǎojié, "to conclude/settle" --
# dan 11:27, dan 11:35, heb 6:16, phi 2:23, luk 12:58, 5 occurrences,
# all genuine). TRADITIONAL text's pypinyin dictionary has no 了結 phrase
# entry (unlike simplified's 了结, already read correctly as liǎojié and
# left untouched), so bare 了 before 結 falls back to the default "le" --
# zh-hant only, the same traditional-dictionary-gap shape as 舍/捨,
# 卷/捲, 乾/干, 耶和華/耶穌 etc. this session. One coincidental collision:
# Jeremiah 5:31's "到了結局" ("the end thereof") contains the same two
# characters in sequence but is really 到了/結局, not 了結 -- excluded by
# requiring the character after 結 not be 局 (pypinyin already reads this
# one correctly in both scripts, confirmed, so no fix needed for it
# either way). No safe single-reading liǎo homophone exists in standard
# Mandarin -- every liao3-tagged character pypinyin's own dictionary
# lists is itself polyphonic (瞭, 蓼, 釕) or archaic/unusual enough to
# risk the same real-device-TTS fallback failure that sank 婻 for 難/难's
# nàn -- substituted with the whole-word synonym 完結 (wánjié, "to come
# to an end") instead, the same approach as 難/难 and 給/给 above.
LIAO3_WORD = "了結"
LIAO3_SYNONYM = "完結"


def liao3_substitution(text: str, i: int, lang: str):
    """i is the index of a 了 that might start 了結 (zh-hant only -- see
    the comment above). Returns (start, end, synonym) or None."""
    if lang != "zh-hant":
        return None
    if text[i : i + len(LIAO3_WORD)] != LIAO3_WORD:
        return None
    after2 = text[i + len(LIAO3_WORD)] if i + len(LIAO3_WORD) < len(text) else ""
    if after2 == "局":
        return None  # 到了結局 (Jeremiah 5:31) -- 到了/結局, not 了結
    return i, i + len(LIAO3_WORD), LIAO3_SYNONYM


SUBS = {
    "zh-hant": {
        "wei2": "維", "wei4": "位", "de": "的", "er": "而", "chang": "常", "zhang3": "掌", "jue": "決", "jiao": "叫",
        "chai": "拆", "wu": "勿", "hang": "航", "zhi1": "之", "ying4": "映", "jiang4": "匠",
        "xiang4": "向", "xing3": "醒", "zhonghit": "仲", "huan2": "環", "jie1": "接", "chong2": "崇",
        "sang1": "桑", "dang4": "擋", "shu3": "鼠", "shuai4": "帥", "zeng1": "增", "qiang3": "搶",
        "jiang4b": "匠", "xiu3": "朽", "xiu4": "秀", "du1": "督", "zhu4": "住", "he4": "賀",
        "huo2": "活", "zhongsow": "眾", "jiao1": "交", "kong4": "控", "mo4": "末",
        "shen1": "深", "ben4": "笨", "sai4": "賽", "se4": "瑟", "dao3": "島", "dao4": "到",
        "sa3": "灑", "jin1": "金", "jie4": "介", "pian2": "駢", "za1": "匝", "jiao4b": "叫",
        "hong4": "訌", "dou4": "豆", "zhan4": "站", "zang1": "贓",
        "dan4": "旦", "cheng2": "成", "juan4": "倦", "feng2": "逢", "feng4": "鳳",
        "xing4": "性", "liang4": "亮", "liang2": "良", "zan3": "攢",
        "nan2": "男", "nan4": "禍",
        "kan1": "刊", "yue4": "岳", "chu3": "楚", "tiao3": "窕",
        "lei3": "蕾", "lei2": "鐳", "pu1": "撲", "pu2": "菩", "hao4": "昊", "meng2": "檬",
        "mo4c": "沫", "tiao2": "條", "tan2": "譚",
    },
    "zh-hans": {
        "wei2": "维", "wei4": "位", "de": "的", "er": "而", "chang": "常", "zhang3": "掌", "jue": "决", "jiao": "叫",
        "chai": "拆", "wu": "勿", "hang": "航", "zhi1": "之", "ying4": "映", "jiang4": "匠",
        "xiang4": "向", "xing3": "醒", "zhonghit": "仲", "huan2": "环", "jie1": "接", "chong2": "崇",
        "sang1": "桑", "dang4": "挡", "shu3": "鼠", "shuai4": "帅", "zeng1": "增", "qiang3": "抢",
        "jiang4b": "匠", "xiu3": "朽", "xiu4": "秀", "du1": "督", "zhu4": "住", "he4": "贺",
        "huo2": "活", "zhongsow": "众", "jiao1": "交", "kong4": "控", "mo4": "末",
        "shen1": "深", "ben4": "笨", "sai4": "赛", "se4": "瑟", "dao3": "岛", "dao4": "到",
        "sa3": "洒", "jin1": "金", "jie4": "介", "pian2": "骈", "za1": "匝", "jiao4b": "叫",
        "hong4": "讧", "dou4": "豆", "zhan4": "站", "zang1": "赃",
        "dan4": "旦", "cheng2": "成", "juan4": "倦", "feng2": "逢", "feng4": "凤",
        "xing4": "性", "liang4": "亮", "liang2": "良", "zan3": "攒",
        "nan2": "男", "nan4": "祸",
        "kan1": "刊", "yue4": "岳", "chu3": "楚", "tiao3": "窕",
        "lei3": "蕾", "lei2": "镭", "pu1": "扑", "pu2": "菩", "hao4": "昊", "meng2": "檬",
        "mo4c": "沫", "tiao2": "条", "tan2": "谭",
    },
}
CHARS = {
    "zh-hant": "為得地兒長覺差惡行只應將相省中還結重喪當數率曾強宿都著和種教空磨參奔塞倒撒禁解便扎嚼哄斗占臟擔盛圈縫興量儹難看樂處挑累僕",
    "zh-hans": "为得地儿长觉差恶行只应将相省中还结重丧当数率曾强宿都著和种教空磨参奔塞倒撒禁解便扎嚼哄斗占脏担盛圈缝兴量儹难看乐处挑累仆",
}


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
    zhi_char = "只"  # zh-hans only -- zh-hant's own 隻 is a different character
    ying_char = "應" if lang == "zh-hant" else "应"
    jiang_char = "將" if lang == "zh-hant" else "将"
    xiang_char = "相"  # identical in both scripts
    sheng_char = "省"  # identical in both scripts
    zhonghit_char = "中"  # identical in both scripts
    huan_char = "還" if lang == "zh-hant" else "还"
    jie_char = "結" if lang == "zh-hant" else "结"
    chong_char = "重"  # identical in both scripts
    sang_char = "喪" if lang == "zh-hant" else "丧"
    dang_char = "當" if lang == "zh-hant" else "当"
    shu_char = "數" if lang == "zh-hant" else "数"
    shuai_char = "率"  # identical in both scripts
    zeng_char = "曾"  # identical in both scripts
    qiang_char = QIANG_CHAR[lang]
    su_char = "宿"  # identical in both scripts
    du_char = "都"  # identical in both scripts
    zhu_char = "著"  # identical in both scripts (see classify_zhu's own comment)
    he_char = "和"  # identical in both scripts
    zhongsow_char = ZHONG_SOW_CHAR[lang]
    jiao1_char = "教"  # identical in both scripts
    kong_char = "空"  # identical in both scripts
    mo_char = "磨"  # identical in both scripts
    can_char = CAN_CHAR[lang]
    ben_char = "奔"  # identical in both scripts
    sai_char = "塞"  # identical in both scripts
    dao_char = "倒"  # identical in both scripts
    sa_char = "撒"  # identical in both scripts
    jin_char = "禁"  # identical in both scripts
    jie4_char = "解"  # identical in both scripts
    bian_char = "便"  # identical in both scripts
    za_char = "扎"  # zh-hans only -- zh-hant's own 紮 is a different character
    jiao4b_char = "嚼"  # identical in both scripts
    hong_char = "哄"  # zh-hans only -- zh-hant's own 鬨 is a different character
    dou_char = "斗"  # zh-hans only -- zh-hant's own 鬥 is a different character
    zhan_char = "占"  # zh-hans only -- zh-hant's own 佔 is a different character
    zang_char = "脏"  # zh-hans only -- zh-hant's own 臟/髒 are different characters
    dan_char = "擔" if lang == "zh-hant" else "担"
    sheng_char2 = "盛"  # identical in both scripts
    quan_char = "圈"  # identical in both scripts
    feng_char = "縫" if lang == "zh-hant" else "缝"
    xingmood_char = "興" if lang == "zh-hant" else "兴"
    liang_char = "量"  # identical in both scripts
    zan_char = "儹"  # identical in both scripts
    nan_char = NAN_CHAR[lang]
    kan_char = "看"  # identical in both scripts
    le_char = LE_CHAR[lang]
    chu_char = CHU_CHAR[lang]
    tiao_char = TIAO_CHAR
    lei_char = LEI_CHAR
    pu_char = "仆"  # zh-hans only -- zh-hant's own 僕 is a different character
    dique_char = "的"  # identical in both scripts -- NOT the same as di_char (地) above
    gei_char = GEI_CHAR[lang]
    yao_char = "要"  # identical in both scripts
    qie_char = QIE_CHAR
    shen2_char = "甚"  # identical in both scripts, but only ever fires in zh-hant -- see shen2_substitution's own comment
    xue_char = "血"  # identical in both scripts
    xue1_char = "削"  # identical in both scripts
    luo_char = "落"  # identical in both scripts
    fen_char = "分"  # identical in both scripts
    si4_char = "似"  # identical in both scripts
    sheng4_char = "乘"  # identical in both scripts
    zuan4_char = "鑽" if lang == "zh-hant" else "钻"
    ji1_char = "幾" if lang == "zh-hant" else "几"
    zai3_char = "載" if lang == "zh-hant" else "载"
    mu2_char = "模"  # identical in both scripts
    ye1_char = "耶"  # identical in both scripts, but only ever fires in zh-hant -- see ye1_substitution's own comment
    da1_char = "答"  # identical in both scripts, but only ever fires in zh-hant -- see da1_substitution's own comment
    duo2_char = "度"  # identical in both scripts, but only ever fires in zh-hant -- see duo2_substitution's own comment
    mo4b_char = "抹"  # identical in both scripts, but only ever fires in zh-hant -- see mo4_substitution's own comment
    bei1_char = "背"  # identical in both scripts, but only ever fires in zh-hant -- see bei1_substitution's own comment
    tu4_char = "吐"  # identical in both scripts, but only ever fires in zh-hant -- see tu4_substitution's own comment
    jian4_char = "監"  # TRADITIONAL only -- zh-hans's own 监 (a different character) already reads 太监 correctly, see jian4_substitution's own comment
    san4_char = "散"  # identical in both scripts -- see san4_substitution's own comment
    pian4_char = "片"  # identical in both scripts -- see pian4_substitution's own comment
    ding4_char = "釘"  # TRADITIONAL only -- zh-hans's own 钉 already reads 钉住 correctly, see ding4_substitution's own comment
    she_char = "舍"  # identical in both scripts -- see she4_substitution's own comment
    juan_char = "卷"  # identical in both scripts -- see juan4_substitution's own comment
    gong_char = "供"  # identical in both scripts, but only ever fires in zh-hant -- see gong4_substitution's own comment
    shao_char = "少"  # identical in both scripts, but only ever fires in zh-hant -- see shao4_substitution's own comment
    geng_char = "更"  # identical in both scripts, but only ever fires in zh-hant -- see geng1_substitution's own comment
    gan_char = "干"  # identical in both scripts -- fires in zh-hant via gan1_substitution's own 無干 fix, and in zh-hans via gan1_hans_substitution's own, much broader, comment above
    gan1c_char = "乾"  # TRADITIONAL only -- see gan1c_substitution's own comment
    jie4b_char = "藉"  # identical in both scripts -- see jie4b_substitution's own comment
    si4b_char = "伺"  # identical in both scripts, but only ever fires in zh-hant -- see si4b_substitution's own comment
    hao_char = "好"  # identical in both scripts -- see hao4_substitution's own comment
    meng_char = "蒙"  # identical in both scripts, but only ever fires in zh-hans -- see meng2_substitution's own comment
    fang3_char = "彷"  # TRADITIONAL only -- see fang3_substitution's own comment
    mo4c_char = "沒" if lang == "zh-hant" else "没"
    tiao2_char = TIAO2_CHAR[lang]
    tan2_char = TAN2_CHAR[lang]
    chen4_char = "稱"  # TRADITIONAL only -- see classify_chen4's own comment
    zi3_char = "仔"  # TRADITIONAL only -- see zi3_substitution's own comment
    du4_char = "肚"  # identical in both scripts, but only ever fires in zh-hans -- see du4_substitution's own comment
    ba3_char = "把"  # identical in both scripts, but only ever fires in zh-hans -- see ba3_substitution's own comment
    liao3_char = "了"  # identical in both scripts, but only ever fires in zh-hant -- see liao3_substitution's own comment
    tuo2_char = TUO2_CHAR[lang]
    bo1_char = "剝" if lang == "zh-hant" else "剥"
    ta1_char = "祂"  # identical in both scripts, always "tā" (same reading as 他) -- not a heteronym at all, but a reader reported it mispronounced on a real device. 祂 is a real, moderately common character (wordfreq zipf 3.66, nothing like 婻's effectively-zero 0.0), used throughout this corpus's own text as the divine pronoun in both scripts, so the risk isn't that it's unknown/obscure the way 婻 was -- but some device TTS voices evidently still don't have it in their own lexicon and fall back to reading its phonetic component 也 (yě) instead, the same failure mode 婻 had. Unconditionally substituted with 他 (same reading, same meaning in context, zero ambiguity) since there's no classification needed -- every occurrence should always read tā.
    subs = SUBS[lang]
    overrides = {}
    stats = {
        "wei2": 0, "wei4": 0, "de": 0, "di": 0, "er": 0, "chang": 0, "zhang3": 0, "jue": 0, "jiao": 0,
        "cha": 0, "e": 0, "xing": 0, "zhi1": 0, "ying4": 0, "jiang4": 0, "xiang4": 0,
        "xing3": 0, "zhonghit": 0, "huan2": 0, "jie1": 0, "chong2": 0, "sang1": 0,
        "dang4": 0, "shu3": 0, "shuai4": 0, "zeng1": 0, "qiang3": 0, "jiang4b": 0,
        "xiu3": 0, "xiu4": 0, "du1": 0, "zhu4": 0, "he4": 0, "huo2": 0, "zhongsow": 0,
        "jiao1": 0, "kong4": 0, "mo4": 0, "mo2": 0, "shen1": 0, "ben4": 0, "sai4": 0, "se4": 0,
        "dao3": 0, "dao4": 0, "sa3": 0, "jin1": 0, "jie4": 0, "pian2": 0, "za1": 0,
        "jiao4b": 0, "hong4": 0, "dou4": 0, "zhan4": 0, "zang1": 0, "dan4": 0,
        "cheng2": 0, "juan4": 0, "feng2": 0, "feng4": 0, "xing4": 0, "liang4": 0,
        "liang2": 0, "zan3": 0, "nan2": 0, "nan4": 0, "kan1": 0, "yue4": 0,
        "chu3": 0, "tiao3": 0, "lei3": 0, "lei2": 0, "pu1": 0, "pu2": 0, "di_que": 0, "gei_ji": 0,
        "yao1": 0, "qie1": 0, "shen2b": 0, "xue4": 0, "xue1": 0, "luo4": 0, "fen1": 0, "fen4": 0, "si4": 0,
        "sheng4": 0, "zuan4": 0, "ji1": 0, "zai3": 0, "mu2": 0, "ye1": 0,
        "da1": 0, "duo2": 0, "mo4b": 0, "bei1": 0, "tu4": 0, "she4": 0,
        "juan4b": 0, "gong4": 0, "shao4": 0, "geng1": 0, "gan1b": 0, "gan1_hans": 0, "gan1c": 0, "jie4b": 0, "si4b": 0, "hao4": 0, "meng2": 0,
        "fang3": 0, "mo4c": 0, "tiao2": 0, "tan2": 0, "chen4": 0, "zi3": 0,
        "du4": 0, "ba3": 0, "e_force": 0, "liao3": 0, "tuo2": 0, "bo1": 0,
        "jian4": 0,
        "san4": 0,
        "pian4": 0,
        "ding4": 0,
        "ta1": 0,
        "verses_changed": 0,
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
                    and (lang != "zh-hans" or zhi_char not in t)
                    and ying_char not in t
                    and jiang_char not in t
                    and xiang_char not in t
                    and sheng_char not in t
                    and zhonghit_char not in t
                    and huan_char not in t
                    and jie_char not in t
                    and chong_char not in t
                    and sang_char not in t
                    and dang_char not in t
                    and shu_char not in t
                    and shuai_char not in t
                    and zeng_char not in t
                    and qiang_char not in t
                    and su_char not in t
                    and du_char not in t
                    and zhu_char not in t
                    and (lang != "zh-hans" or "着书" not in t)
                    and he_char not in t
                    and zhongsow_char not in t
                    and jiao1_char not in t
                    and kong_char not in t
                    and mo_char not in t
                    and can_char not in t
                    and ben_char not in t
                    and sai_char not in t
                    and dao_char not in t
                    and sa_char not in t
                    and jin_char not in t
                    and jie4_char not in t
                    and bian_char not in t
                    and (lang != "zh-hans" or za_char not in t)
                    and jiao4b_char not in t
                    and (lang != "zh-hans" or hong_char not in t)
                    and (lang != "zh-hans" or dou_char not in t)
                    and (lang != "zh-hans" or zhan_char not in t)
                    and (lang != "zh-hans" or zang_char not in t)
                    and dan_char not in t
                    and sheng_char2 not in t
                    and quan_char not in t
                    and feng_char not in t
                    and xingmood_char not in t
                    and liang_char not in t
                    and zan_char not in t
                    and nan_char not in t
                    and kan_char not in t
                    and le_char not in t
                    and chu_char not in t
                    and tiao_char not in t
                    and lei_char not in t
                    and (lang != "zh-hans" or pu_char not in t)
                    and dique_char not in t
                    and gei_char not in t
                    and yao_char not in t
                    and qie_char not in t
                    and shen2_char not in t
                    and xue_char not in t
                    and xue1_char not in t
                    and luo_char not in t
                    and fen_char not in t
                    and si4_char not in t
                    and sheng4_char not in t
                    and zuan4_char not in t
                    and ji1_char not in t
                    and zai3_char not in t
                    and mu2_char not in t
                    and ye1_char not in t
                    and da1_char not in t
                    and duo2_char not in t
                    and mo4b_char not in t
                    and bei1_char not in t
                    and tu4_char not in t
                    and she_char not in t
                    and juan_char not in t
                    and (lang != "zh-hant" or gong_char not in t)
                    and (lang != "zh-hant" or shao_char not in t)
                    and (lang != "zh-hant" or geng_char not in t)
                    and gan_char not in t
                    and (lang != "zh-hant" or gan1c_char not in t)
                    and jie4b_char not in t
                    and (lang != "zh-hant" or si4b_char not in t)
                    and hao_char not in t
                    and (lang != "zh-hans" or meng_char not in t)
                    and (lang != "zh-hant" or fang3_char not in t)
                    and mo4c_char not in t
                    and tiao2_char not in t
                    and tan2_char not in t
                    and (lang != "zh-hant" or chen4_char not in t)
                    and (lang != "zh-hant" or zi3_char not in t)
                    and (lang != "zh-hans" or du4_char not in t)
                    and (lang != "zh-hans" or ba3_char not in t)
                    and (lang != "zh-hant" or liao3_char not in t)
                    and tuo2_char not in t
                    and (lang != "zh-hans" or bo1_char not in t)
                    and (lang != "zh-hant" or jian4_char not in t)
                    and san4_char not in t
                    and pian4_char not in t
                    and (lang != "zh-hant" or ding4_char not in t)
                    and ta1_char not in t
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
                    cls = classify_chang(t, i, lang)
                    if cls:
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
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
                    elif e_force_e_substitution(t, i, lang):
                        new_chars[i] = "遏"
                        stats["e_force"] += 1
                        changed = True
                for m in re.finditer(xing_char, t):
                    i = m.start()
                    if classify_xing(t, i, lang):
                        new_chars[i] = subs["hang"]
                        stats["xing"] += 1
                        changed = True
                if lang == "zh-hans":
                    for m in re.finditer(zhi_char, t):
                        i = m.start()
                        if classify_zhi(t, i):
                            new_chars[i] = subs["zhi1"]
                            stats["zhi1"] += 1
                            changed = True
                for m in re.finditer(ying_char, t):
                    i = m.start()
                    if classify_ying(t, i, lang):
                        new_chars[i] = subs["ying4"]
                        stats["ying4"] += 1
                        changed = True
                for m in re.finditer(jiang_char, t):
                    i = m.start()
                    if classify_jiang(t, i, lang):
                        new_chars[i] = subs["jiang4"]
                        stats["jiang4"] += 1
                        changed = True
                for m in re.finditer(xiang_char, t):
                    i = m.start()
                    if classify_xiang(t, i):
                        new_chars[i] = subs["xiang4"]
                        stats["xiang4"] += 1
                        changed = True
                for m in re.finditer(sheng_char, t):
                    i = m.start()
                    if classify_sheng(t, i):
                        new_chars[i] = subs["xing3"]
                        stats["xing3"] += 1
                        changed = True
                for m in re.finditer(zhonghit_char, t):
                    i = m.start()
                    if classify_zhonghit(t, i):
                        new_chars[i] = subs["zhonghit"]
                        stats["zhonghit"] += 1
                        changed = True
                for m in re.finditer(huan_char, t):
                    i = m.start()
                    if classify_huan(t, i, lang):
                        new_chars[i] = subs["huan2"]
                        stats["huan2"] += 1
                        changed = True
                for m in re.finditer(jie_char, t):
                    i = m.start()
                    if classify_jie(t, i, lang):
                        new_chars[i] = subs["jie1"]
                        stats["jie1"] += 1
                        changed = True
                for m in re.finditer(chong_char, t):
                    i = m.start()
                    if classify_chong(t, i, lang):
                        new_chars[i] = subs["chong2"]
                        stats["chong2"] += 1
                        changed = True
                for m in re.finditer(sang_char, t):
                    i = m.start()
                    if classify_sang(t, i, lang):
                        new_chars[i] = subs["sang1"]
                        stats["sang1"] += 1
                        changed = True
                for m in re.finditer(dang_char, t):
                    i = m.start()
                    if classify_dang(t, i, lang):
                        new_chars[i] = subs["dang4"]
                        stats["dang4"] += 1
                        changed = True
                for m in re.finditer(shu_char, t):
                    i = m.start()
                    if classify_shu(t, i):
                        new_chars[i] = subs["shu3"]
                        stats["shu3"] += 1
                        changed = True
                for m in re.finditer(shuai_char, t):
                    i = m.start()
                    if classify_shuai(t, i):
                        new_chars[i] = subs["shuai4"]
                        stats["shuai4"] += 1
                        changed = True
                for m in re.finditer(zeng_char, t):
                    i = m.start()
                    if classify_zeng(t, i, lang):
                        new_chars[i] = subs["zeng1"]
                        stats["zeng1"] += 1
                        changed = True
                for m in re.finditer(qiang_char, t):
                    i = m.start()
                    cls = classify_qiang(t, i, lang)
                    if cls:
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
                        changed = True
                for m in re.finditer(su_char, t):
                    i = m.start()
                    cls = classify_su(t, i)
                    if cls:
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
                        changed = True
                for m in re.finditer(du_char, t):
                    i = m.start()
                    if classify_du(t, i):
                        new_chars[i] = subs["du1"]
                        stats["du1"] += 1
                        changed = True
                for m in re.finditer(zhu_char, t):
                    i = m.start()
                    if classify_zhu(t, i):
                        new_chars[i] = subs["zhu4"]
                        stats["zhu4"] += 1
                        changed = True
                # zh-hans only: Ecclesiastes 12:12's own 著書->着书
                # conversion is the one exception that DID simplify
                # correctly, so 著 was never found there for the loop just
                # above to catch -- see classify_zhu's own comment. Guarded
                # against 2 Kings 22:13's "遵着書上" false positive the same
                # way the loop above guards its zh-hant "遵著" counterpart.
                if lang == "zh-hans":
                    zhushu_idx = t.find("着书")
                    if zhushu_idx != -1 and t[max(0, zhushu_idx - 1) : zhushu_idx] != "遵":
                        new_chars[zhushu_idx] = subs["zhu4"]
                        stats["zhu4"] += 1
                        changed = True
                for m in re.finditer(he_char, t):
                    i = m.start()
                    cls = classify_he(t, i)
                    if cls:
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
                        changed = True
                for m in re.finditer(zhongsow_char, t):
                    i = m.start()
                    if classify_zhongsow(t, i, lang):
                        new_chars[i] = subs["zhongsow"]
                        stats["zhongsow"] += 1
                        changed = True
                for m in re.finditer(jiao1_char, t):
                    i = m.start()
                    if classify_jiao1(t, i, lang):
                        new_chars[i] = subs["jiao1"]
                        stats["jiao1"] += 1
                        changed = True
                for m in re.finditer(kong_char, t):
                    i = m.start()
                    if classify_kong(t, i, lang):
                        new_chars[i] = subs["kong4"]
                        stats["kong4"] += 1
                        changed = True
                for m in re.finditer(mo_char, t):
                    i = m.start()
                    if classify_mo(t, i):
                        new_chars[i] = subs["mo4"]
                        stats["mo4"] += 1
                        changed = True
                    if mo2_substitution(t, i, lang):
                        new_chars[i] = "魔"
                        stats["mo2"] += 1
                        changed = True
                for m in re.finditer(can_char, t):
                    i = m.start()
                    if classify_can(t, i, lang):
                        new_chars[i] = subs["shen1"]
                        stats["shen1"] += 1
                        changed = True
                for m in re.finditer(ben_char, t):
                    i = m.start()
                    if classify_ben(t, i):
                        new_chars[i] = subs["ben4"]
                        stats["ben4"] += 1
                        changed = True
                for m in re.finditer(sai_char, t):
                    i = m.start()
                    cls = classify_sai(t, i, lang)
                    if cls:
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
                        changed = True
                for m in re.finditer(dao_char, t):
                    i = m.start()
                    cls = classify_dao(t, i)
                    new_chars[i] = subs[cls]
                    stats[cls] += 1
                    changed = True
                for m in re.finditer(sa_char, t):
                    i = m.start()
                    if classify_sa(t, i, lang):
                        new_chars[i] = subs["sa3"]
                        stats["sa3"] += 1
                        changed = True
                for m in re.finditer(jin_char, t):
                    i = m.start()
                    if classify_jin(t, i):
                        new_chars[i] = subs["jin1"]
                        stats["jin1"] += 1
                        changed = True
                for m in re.finditer(jie4_char, t):
                    i = m.start()
                    if classify_jie4(t, i, lang):
                        new_chars[i] = subs["jie4"]
                        stats["jie4"] += 1
                        changed = True
                for m in re.finditer(bian_char, t):
                    i = m.start()
                    if classify_bian(t, i):
                        new_chars[i] = subs["pian2"]
                        stats["pian2"] += 1
                        changed = True
                if lang == "zh-hans":
                    for m in re.finditer(za_char, t):
                        i = m.start()
                        if classify_za(t, i):
                            new_chars[i] = subs["za1"]
                            stats["za1"] += 1
                            changed = True
                for m in re.finditer(jiao4b_char, t):
                    i = m.start()
                    if classify_jiao4b(t, i):
                        new_chars[i] = subs["jiao4b"]
                        stats["jiao4b"] += 1
                        changed = True
                if lang == "zh-hans":
                    for m in re.finditer(hong_char, t):
                        i = m.start()
                        if classify_hong(t, i):
                            new_chars[i] = subs["hong4"]
                            stats["hong4"] += 1
                            changed = True
                if lang == "zh-hans":
                    for m in re.finditer(dou_char, t):
                        i = m.start()
                        if classify_dou(t, i):
                            new_chars[i] = subs["dou4"]
                            stats["dou4"] += 1
                            changed = True
                    for m in re.finditer(zhan_char, t):
                        i = m.start()
                        if classify_zhan(t, i):
                            new_chars[i] = subs["zhan4"]
                            stats["zhan4"] += 1
                            changed = True
                    for m in re.finditer(zang_char, t):
                        i = m.start()
                        if classify_zang(t, i):
                            new_chars[i] = subs["zang1"]
                            stats["zang1"] += 1
                            changed = True
                for m in re.finditer(dan_char, t):
                    i = m.start()
                    if classify_dan(t, i):
                        new_chars[i] = subs["dan4"]
                        stats["dan4"] += 1
                        changed = True
                for m in re.finditer(sheng_char2, t):
                    i = m.start()
                    if classify_sheng_cheng(t, i, lang):
                        new_chars[i] = subs["cheng2"]
                        stats["cheng2"] += 1
                        changed = True
                for m in re.finditer(quan_char, t):
                    i = m.start()
                    if classify_quan(t, i, lang):
                        new_chars[i] = subs["juan4"]
                        stats["juan4"] += 1
                        changed = True
                for m in re.finditer(feng_char, t):
                    i = m.start()
                    cls = classify_feng(t, i, lang)
                    new_chars[i] = subs[cls]
                    stats[cls] += 1
                    changed = True
                for m in re.finditer(xingmood_char, t):
                    i = m.start()
                    if classify_xing_mood(t, i):
                        new_chars[i] = subs["xing4"]
                        stats["xing4"] += 1
                        changed = True
                for m in re.finditer(liang_char, t):
                    i = m.start()
                    cls = classify_liang(t, i)
                    new_chars[i] = subs[cls]
                    stats[cls] += 1
                    changed = True
                for m in re.finditer(zan_char, t):
                    i = m.start()
                    if classify_zan(t, i):
                        new_chars[i] = subs["zan3"]
                        stats["zan3"] += 1
                        changed = True
                for m in re.finditer(nan_char, t):
                    i = m.start()
                    cls = classify_nan(t, i, lang)
                    stats[cls] += 1
                    changed = True
                    if cls == "nan2":
                        new_chars[i] = subs["nan2"]
                    else:
                        start, end, syn = nan4_substitution(t, i, lang)
                        new_chars[start] = syn
                        for k in range(start + 1, end):
                            new_chars[k] = ""
                for m in re.finditer(kan_char, t):
                    i = m.start()
                    if classify_kan(t, i, lang):
                        new_chars[i] = subs["kan1"]
                        stats["kan1"] += 1
                        changed = True
                for m in re.finditer(le_char, t):
                    i = m.start()
                    if classify_le(t, i, lang):
                        new_chars[i] = subs["yue4"]
                        stats["yue4"] += 1
                        changed = True
                for m in re.finditer(chu_char, t):
                    i = m.start()
                    if classify_chu(t, i, lang):
                        new_chars[i] = subs["chu3"]
                        stats["chu3"] += 1
                        changed = True
                for m in re.finditer(tiao_char, t):
                    i = m.start()
                    if classify_tiao(t, i, lang):
                        new_chars[i] = subs["tiao3"]
                        stats["tiao3"] += 1
                        changed = True
                for m in re.finditer(lei_char, t):
                    i = m.start()
                    cls = classify_lei(t, i, lang)
                    if cls:
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
                        changed = True
                if lang == "zh-hans":
                    for m in re.finditer(pu_char, t):
                        i = m.start()
                        cls = classify_pu(t, i)
                        new_chars[i] = subs[cls]
                        stats[cls] += 1
                        changed = True
                for m in re.finditer(dique_char, t):
                    i = m.start()
                    result = di_substitution(t, i, lang)
                    if result:
                        start, end, syn = result
                        new_chars[start] = syn
                        for k in range(start + 1, end):
                            new_chars[k] = ""
                        stats["di_que"] += 1
                        changed = True
                for m in re.finditer(gei_char, t):
                    i = m.start()
                    result = gei_substitution(t, i, lang)
                    if result:
                        start, end, syn = result
                        new_chars[start] = syn
                        for k in range(start + 1, end):
                            new_chars[k] = ""
                        stats["gei_ji"] += 1
                        changed = True
                for m in re.finditer(yao_char, t):
                    i = m.start()
                    if yao_substitution(t, i, lang):
                        new_chars[i] = "腰"
                        stats["yao1"] += 1
                        changed = True
                for m in re.finditer(qie_char, t):
                    i = m.start()
                    result = qie_substitution(t, i, lang)
                    if result:
                        start, end, syn = result
                        new_chars[start] = syn
                        for k in range(start + 1, end):
                            new_chars[k] = ""
                        stats["qie1"] += 1
                        changed = True
                for m in re.finditer(shen2_char, t):
                    i = m.start()
                    if shen2_substitution(t, i):
                        new_chars[i] = "神"
                        stats["shen2b"] += 1
                        changed = True
                for m in re.finditer(xue_char, t):
                    i = m.start()
                    if xue4_substitution(t, i):
                        new_chars[i] = XUE_HOMOPHONE[lang]
                        stats["xue4"] += 1
                        changed = True
                for m in re.finditer(xue1_char, t):
                    i = m.start()
                    if xue1_substitution(t, i):
                        new_chars[i] = "靴"
                        stats["xue1"] += 1
                        changed = True
                for m in re.finditer(luo_char, t):
                    i = m.start()
                    if luo_substitution(t, i):
                        new_chars[i] = "洛"
                        stats["luo4"] += 1
                        changed = True
                for m in re.finditer(fen_char, t):
                    i = m.start()
                    if fen1_substitution(t, i):
                        new_chars[i] = "芬"
                        stats["fen1"] += 1
                        changed = True
                    if fen4_substitution(t, i, lang):
                        new_chars[i] = "份"
                        stats["fen4"] += 1
                        changed = True
                for m in re.finditer(si4_char, t):
                    i = m.start()
                    if si4_substitution(t, i):
                        new_chars[i] = "祀"
                        stats["si4"] += 1
                        changed = True
                for m in re.finditer(sheng4_char, t):
                    i = m.start()
                    if sheng4_substitution(t, i):
                        new_chars[i] = "剩"
                        stats["sheng4"] += 1
                        changed = True
                for m in re.finditer(zuan4_char, t):
                    i = m.start()
                    if zuan4_substitution(t, i, lang):
                        new_chars[i] = "攥"
                        stats["zuan4"] += 1
                        changed = True
                for m in re.finditer(ji1_char, t):
                    i = m.start()
                    if ji1_substitution(t, i):
                        new_chars[i] = "基"
                        stats["ji1"] += 1
                        changed = True
                for m in re.finditer(zai3_char, t):
                    i = m.start()
                    if zai3_substitution(t, i):
                        new_chars[i] = "宰"
                        stats["zai3"] += 1
                        changed = True
                for m in re.finditer(mu2_char, t):
                    i = m.start()
                    result = mu2_substitution(t, i, lang)
                    if result:
                        start, end, syn = result
                        new_chars[start] = syn
                        for k in range(start + 1, end):
                            new_chars[k] = ""
                        stats["mu2"] += 1
                        changed = True
                for m in re.finditer(ye1_char, t):
                    i = m.start()
                    if ye1_substitution(t, i):
                        new_chars[i] = "椰"
                        stats["ye1"] += 1
                        changed = True
                for m in re.finditer(da1_char, t):
                    i = m.start()
                    if da1_substitution(t, i):
                        new_chars[i] = "搭"
                        stats["da1"] += 1
                        changed = True
                for m in re.finditer(duo2_char, t):
                    i = m.start()
                    if duo2_substitution(t, i):
                        new_chars[i] = "奪"
                        stats["duo2"] += 1
                        changed = True
                for m in re.finditer(mo4b_char, t):
                    i = m.start()
                    if mo4_substitution(t, i):
                        new_chars[i] = "末"
                        stats["mo4b"] += 1
                        changed = True
                for m in re.finditer(bei1_char, t):
                    i = m.start()
                    if bei1_substitution(t, i):
                        new_chars[i] = "杯"
                        stats["bei1"] += 1
                        changed = True
                for m in re.finditer(tu4_char, t):
                    i = m.start()
                    if tu4_substitution(t, i):
                        new_chars[i] = "兔"
                        stats["tu4"] += 1
                        changed = True
                for m in re.finditer(she_char, t):
                    i = m.start()
                    if she4_substitution(t, i, lang):
                        new_chars[i] = "社"
                        stats["she4"] += 1
                        changed = True
                for m in re.finditer(juan_char, t):
                    i = m.start()
                    if juan4_substitution(t, i, lang):
                        new_chars[i] = "眷"
                        stats["juan4b"] += 1
                        changed = True
                if lang == "zh-hant":
                    for m in re.finditer(gong_char, t):
                        i = m.start()
                        if gong4_substitution(t, i):
                            new_chars[i] = "共"
                            stats["gong4"] += 1
                            changed = True
                    for m in re.finditer(shao_char, t):
                        i = m.start()
                        if shao4_substitution(t, i, lang):
                            new_chars[i] = "紹"
                            stats["shao4"] += 1
                            changed = True
                    for m in re.finditer(geng_char, t):
                        i = m.start()
                        if geng1_substitution(t, i):
                            new_chars[i] = "耕"
                            stats["geng1"] += 1
                            changed = True
                    for m in re.finditer(gan_char, t):
                        i = m.start()
                        if gan1_substitution(t, i):
                            new_chars[i] = "甘"
                            stats["gan1b"] += 1
                            changed = True
                    for m in re.finditer(gan1c_char, t):
                        i = m.start()
                        if gan1c_substitution(t, i):
                            new_chars[i] = "甘"
                            stats["gan1c"] += 1
                            changed = True
                    for m in re.finditer(si4b_char, t):
                        i = m.start()
                        if si4b_substitution(t, i):
                            new_chars[i] = "祀"
                            stats["si4b"] += 1
                            changed = True
                if lang == "zh-hans":
                    for m in re.finditer(gan_char, t):
                        i = m.start()
                        if gan1_hans_substitution(t, i):
                            new_chars[i] = "甘"
                            stats["gan1_hans"] += 1
                            changed = True
                for m in re.finditer(jie4b_char, t):
                    i = m.start()
                    if jie4b_substitution(t, i):
                        new_chars[i] = "戒"
                        stats["jie4b"] += 1
                        changed = True
                for m in re.finditer(hao_char, t):
                    i = m.start()
                    if hao4_substitution(t, i, lang):
                        new_chars[i] = subs["hao4"]
                        stats["hao4"] += 1
                        changed = True
                if lang == "zh-hans":
                    for m in re.finditer(meng_char, t):
                        i = m.start()
                        if meng2_substitution(t, i, lang):
                            new_chars[i] = subs["meng2"]
                            stats["meng2"] += 1
                            changed = True
                if lang == "zh-hant":
                    for m in re.finditer(fang3_char, t):
                        i = m.start()
                        if fang3_substitution(t, i):
                            new_chars[i] = "舫"
                            stats["fang3"] += 1
                            changed = True
                for m in re.finditer(mo4c_char, t):
                    i = m.start()
                    if classify_mo4c(t, i, lang):
                        new_chars[i] = subs["mo4c"]
                        stats["mo4c"] += 1
                        changed = True
                for m in re.finditer(tiao2_char, t):
                    i = m.start()
                    if classify_tiao2(t, i, lang):
                        new_chars[i] = subs["tiao2"]
                        stats["tiao2"] += 1
                        changed = True
                for m in re.finditer(tan2_char, t):
                    i = m.start()
                    if classify_tan2(t, i, lang):
                        new_chars[i] = subs["tan2"]
                        stats["tan2"] += 1
                        changed = True
                if lang == "zh-hant":
                    for m in re.finditer(chen4_char, t):
                        i = m.start()
                        if classify_chen4(t, i):
                            new_chars[i] = "襯"
                            stats["chen4"] += 1
                            changed = True
                    for m in re.finditer(zi3_char, t):
                        i = m.start()
                        if zi3_substitution(t, i):
                            new_chars[i] = "籽"
                            stats["zi3"] += 1
                            changed = True
                if lang == "zh-hans":
                    for m in re.finditer(du4_char, t):
                        i = m.start()
                        if du4_substitution(t, i, lang):
                            new_chars[i] = "渡"
                            stats["du4"] += 1
                            changed = True
                    for m in re.finditer(ba3_char, t):
                        i = m.start()
                        if ba3_substitution(t, i, lang):
                            new_chars[i] = "靶"
                            stats["ba3"] += 1
                            changed = True
                if lang == "zh-hant":
                    for m in re.finditer(liao3_char, t):
                        i = m.start()
                        result = liao3_substitution(t, i, lang)
                        if result:
                            start, end, syn = result
                            new_chars[start] = syn
                            for k in range(start + 1, end):
                                new_chars[k] = ""
                            stats["liao3"] += 1
                            changed = True
                for m in re.finditer(tuo2_char, t):
                    i = m.start()
                    if tuo2_substitution(t, i, lang):
                        new_chars[i] = "陀"
                        stats["tuo2"] += 1
                        changed = True
                if lang == "zh-hans":
                    for m in re.finditer(bo1_char, t):
                        i = m.start()
                        if bo1_substitution(t, i):
                            new_chars[i] = "玻"
                            stats["bo1"] += 1
                            changed = True
                if lang == "zh-hant":
                    for m in re.finditer(jian4_char, t):
                        i = m.start()
                        if jian4_substitution(t, i):
                            new_chars[i] = "件"
                            stats["jian4"] += 1
                            changed = True
                for m in re.finditer(san4_char, t):
                    i = m.start()
                    result = san4_substitution(t, i, lang)
                    if result:
                        start, end, syn = result
                        new_chars[start] = syn
                        for k in range(start + 1, end):
                            new_chars[k] = ""
                        stats["san4"] += 1
                        changed = True
                for m in re.finditer(pian4_char, t):
                    i = m.start()
                    if pian4_substitution(t, i):
                        new_chars[i] = "騙" if lang == "zh-hant" else "骗"
                        stats["pian4"] += 1
                        changed = True
                if lang == "zh-hant":
                    for m in re.finditer(ding4_char, t):
                        i = m.start()
                        if ding4_substitution(t, i):
                            new_chars[i] = "定"
                            stats["ding4"] += 1
                            changed = True
                for m in re.finditer(ta1_char, t):
                    i = m.start()
                    new_chars[i] = "他"
                    stats["ta1"] += 1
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
