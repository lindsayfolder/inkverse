import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { VitePWA } from "vite-plugin-pwa";

// GitHub Pages serves project sites from a /<repo-name>/ subpath, not root.
// Set DEPLOY_BASE=/inkverse/ when building for that target; leave
// unset (defaults to "/") for Vercel/Netlify/Cloudflare Pages or local use,
// where the app is served from the domain root.
const BASE = process.env.DEPLOY_BASE || "/";

// https://vite.dev/config/
export default defineConfig({
  base: BASE,
  plugins: [
    react(),
    VitePWA({
      // "autoUpdate" makes vite-plugin-pwa's client script silently
      // auto-activate and reload on its own schedule, which completely
      // bypasses onNeedRefresh — the manual "Check for updates" / "Update
      // available" flow in lib/appUpdate.ts would never fire. "prompt" is
      // required for that flow: a new service worker installs and waits,
      // onNeedRefresh fires so Settings can show "Update available," and
      // activation only happens when the reader taps "Update now" (see
      // main.tsx / lib/appUpdate.ts).
      registerType: "prompt",
      // Registered manually in main.tsx via virtual:pwa-register.
      injectRegister: false,
      includeAssets: ["icons/icon-192.png", "icons/icon-512.png"],
      manifest: {
        name: "Inkverse — AI Bible Reader",
        short_name: "Inkverse",
        description: "A comic-styled, AI-assisted Bible reader with English and Chinese versions.",
        theme_color: "#c97a12",
        background_color: "#f1e9d8",
        display: "standalone",
        orientation: "portrait",
        start_url: BASE,
        scope: BASE,
        icons: [
          { src: `${BASE}icons/icon-192.png`, sizes: "192x192", type: "image/png" },
          { src: `${BASE}icons/icon-512.png`, sizes: "512x512", type: "image/png" },
          { src: `${BASE}icons/icon-maskable-512.png`, sizes: "512x512", type: "image/png", purpose: "maskable" },
        ],
      },
      workbox: {
        // Only the small app shell is precached at install time (~300KB) —
        // deliberately, so the service worker installs fast and reliably
        // even on iOS Safari, which doesn't guarantee an install event can
        // run indefinitely in the background. The rest of the library —
        // scripture (66 books x 4 versions), insights and explain (66
        // books x 3 languages each), character bios (every named
        // individual x 3 languages, plus a per-book appearance manifest),
        // book intros, and all 21 maps — is instead downloaded from
        // ordinary page code after the app has booted (see
        // lib/bulkOfflineDownload.ts), in small resumable batches that
        // write into the exact same cache names these runtime-caching
        // rules read from — so a lazy fetch from scripture.ts/insights.ts/
        // maps.ts transparently finds it already cached, same as before.
        // An earlier version tried to precache everything atomically
        // inside the install event and got stuck partway on iOS with no
        // way to resume; this version can pause/resume around backgrounding
        // and retries failed files individually instead of all-or-nothing.
        globPatterns: ["**/*.{js,css,html,woff2,png}"],
        runtimeCaching: [
          {
            urlPattern: /\/bible\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              // Bumped to v2 because the scripture text itself changed (the
              // 他/祂 divine-pronoun pass) — CacheFirst never re-checks the
              // network once a URL is cached, so a reader who'd already
              // opened a book pre-pass would otherwise keep seeing the old
              // wording forever, even after updating the app shell. Renaming
              // the cache bucket is what actually forces a re-fetch; bump
              // the suffix again for any future correction to shipped
              // scripture text.
              // Bumped again to v3: the zh-hans text used the Traditional
              // particle 著 (帶著/接著/照著) throughout instead of the
              // correct Simplified 着 — see scripts/fix-zhuo-particle.py.
              // Bumped again to v4: the ~15 largest books (Genesis, Psalms,
              // ...) were split into 2-3 part files each (see
              // lib/bookSplits.ts) so opening one chapter no longer
              // downloads the whole book — the URL set changed, so the old
              // whole-book files need to be dropped, not just added to.
              // maxEntries raised to match: 51 unsplit books + 35 part
              // files across the ~15 split ones = 86 files/version x 4
              // versions = 344, with headroom.
              // Bumped again to v5: the Chinese text used the archaic 1919
              // transliteration 利巴嫩 for "Lebanon" throughout, instead of
              // 黎巴嫩 (the modern standard spelling every current CUV
              // reprint and mainstream Bible app uses) -- see
              // scripts/fix-lebanon-spelling.py.
              // Bumped again to v6: three more archaic place-name spellings
              // (Spain, Damascus, Crete, Cyprus) fixed the same way -- see
              // scripts/fix-archaic-placenames.py.
              // Bumped again to v7: 该撒/該撒 (Caesar) -> 凯撒/凱撒, same
              // way again.
              // Bumped again to v8: v6's Damascus fix only had the
              // Simplified pair (大马色 -> 大马士革) -- missed every
              // Traditional Chinese file (大馬色, with the traditional 馬
              // character) entirely. A reader's screenshot in 繁體 mode
              // caught it.
              // Bumped again to v9: zh-hans used 义大利 for "Italy" -- a
              // naive character-by-character simplification of Taiwan's
              // 義大利, not the actual Mainland standard term, which is an
              // entirely different word, 意大利. A different category of
              // bug from the others above (wrong word, not an old word) --
              // see scripts/fix-italy-spelling.py.
              // Bumped again to v10: 69 verses in both zh-hans and zh-hant
              // held the literal placeholder "a" instead of real text --
              // left over from the data pipeline mishandling verse slots
              // that the Chinese Union Version's own versification merges
              // into a neighboring verse (e.g. 1 Chronicles 16:39-40,
              // Psalm 8:6-8). Fixed to the empty string, matching the
              // app's existing convention for genuinely omitted verses.
              // Bumped again to v11: public/bible/web -- every instance of
              // "Yahweh" changed to "Jehovah" (same Hebrew name, the WEB's
              // translators' vocalization choice vs. the one most readers
              // of this app already know from the Chinese 耶和華
              // tradition). Public-domain text, by request.
              // Bumped again to v14: 1 Kings 9:24 (zh-hans/zh-hant) used
              // the wrong pronoun -- 他 (him) where the subject is
              // Pharaoh's daughter, should be 她 (her).
              // Bumped again to v15: two garbled-duplication typos found in
              // a routine audit -- 1 Kings 14:5 had "此此如此" (should be
              // "如此如此", matching KJV "thus and thus shalt thou say"),
              // and 1 John 4:2 had a duplicated 的/的 ("...神的的；" should
              // be "...肉身來的，就是出於神的；", matching KJV "is come in
              // the flesh is of God"). Both zh-hans and zh-hant.
              // Bumped again to v16: Revelation 3:20 had "我與他他與我一同
              // 坐席" (duplicated 他) -- should be "我與他，他也與我一同坐
              // 席", matching KJV "I will sup with him, and he with me".
              // Bumped again to v17: Acts 8:27's "埃提阿伯" (archaic 1919
              // CUV transliteration of Ethiopia) updated to the modern
              // standard term -- 埃塞俄比亚 (zh-hans, Mainland standard) /
              // 衣索匹亞 (zh-hant, Taiwan standard), matching 和合本2010
              // (RCUV) and every other current Bible translation/app.
              // Bumped again to v18: "約但/约但" (archaic 1919 CUV
              // transliteration of the Jordan river/region) updated to
              // "約旦/约旦", the modern standard spelling adopted in the
              // 1988 revision and retained by 和合本2010 (RCUV) -- 220
              // occurrences per language across 30 scripture files each.
              // Also in this bump: a bracket-balance audit found 23
              // missing/stray full-width quotation marks (「」『』) across
              // 8 files (luk-2, job, gen-3, jer-1, jer-2, est, ezr, joh),
              // each verified against the file's own internal parallel
              // structure before fixing. Both zh-hans and zh-hant.
              // Bumped again to v19: KJV Daniel 2:1 was missing a comma
              // ("Nebuchadnezzar Nebuchadnezzar" -> "Nebuchadnezzar,
              // Nebuchadnezzar"), confirmed against standard KJV editions.
              // Bumped again to v20: a full Chinese-punctuation audit (both
              // zh-hant and zh-hans, cross-checked against the zh/cuv
              // dataset in MaatheusGois/bible and against each other) found
              // 77 genuine punctuation errors across 35 files -- half-width
              // ASCII punctuation mixed into the full-width Chinese text
              // (!?,), stray/duplicated ASCII periods left over from the
              // data pipeline (e.g. "亞撒利雅.。" -> "亞撒利雅。"), a
              // garbled "...." in Romans 8:34 corrected to the corpus's own
              // "……" ellipsis convention, seven stray curly braces with no
              // legitimate use anywhere in the corpus, a handful of
              // stray/missing/mismatched full-width parentheses (incl. one
              // "〉" angle bracket used where "）" was meant, in John 4:8),
              // duplicated full-width marks ("：：", "，，"), a few odd
              // adjacent-punctuation combinations ("？。", "；。"), and
              // about 18 verses missing their sentence-final punctuation
              // entirely, each confirmed against the verse's own clause
              // structure and/or the standard CUV reading. Both zh-hans and
              // zh-hant; none of this touched wording or the brackets fixed
              // in v18's bracket-balance pass.
              // Bumped again to v21: 6 lost-in-conversion mojibake "�"
              // characters restored to the real word they replaced --
              // Colossians 1:29, Jeremiah 29:6 (both "�" -> "裡"/"里",
              // "within"), James 5:3 x2 and Matthew 6:19-20 x2 (all "�"
              // -> "鏽"/"锈", "rust", matching the app's own existing
              // usage elsewhere). Also: a stray Latin "s" removed from
              // Acts 5:12 ("神蹟s奇事" -> "神蹟奇事"), Acts 21:29's
              // missing trailing clause "進了殿/进了殿" restored (it
              // ended bare on "帶他/带他"), and Psalm 63:6 changed from
              // an editorial note ("合和譯本併入上一節") to the empty
              // string, matching the app's established convention (see
              // v10 above) for verses CUV's own versification merges
              // into a neighboring verse. Both zh-hans and zh-hant.
              // Bumped again to v22: zh-hans only -- 1057 occurrences of
              // "甚么" (the naive, character-by-character OpenCC
              // conversion of zh-hant's "甚麼") changed to "什么", the
              // actual Mainland standard spelling for "what", across all
              // 75 affected files. zh-hant's own "甚麼" is unchanged --
              // it's the correct, established CUV wording there.
              // Bumped again to v23: a reader was still seeing "甚么" in
              // Genesis 3 zh-hans after confirming (via the app's own
              // "App Update" check) they were already on the latest
              // service worker -- so this wasn't a stale-SW problem, it
              // was CacheFirst having permanently cached a stale response
              // for this one URL, almost certainly fetched during the
              // brief GitHub Pages CDN-propagation window right after the
              // v22 deploy. CacheFirst never revalidates an entry once
              // it's cached, so only a fresh cache name forces a redo.
              // Bumped again to v24: zh-hans only -- 11 occurrences of 镕
              // (róng), a rare archaic variant character today used mainly
              // in proper nouns, changed to 熔, the modern standard
              // character for "to melt" this word actually means in every
              // one of its occurrences here (镕化/熔化, e.g. Psalm 22:14) --
              // see scripts/fix-rong-melt.py. zh-hant's own 鎔 (the direct,
              // non-drifted OpenCC source of zh-hans's 镕) is unchanged, a
              // reader having scoped this request to the Simplified
              // edition only.
              // Bumped again to v25: Ecclesiastes 7:1, both scripts -- a
              // duplicated-character typo, "美好的的膏油" (one 的 too many),
              // fixed to "美好的膏油". Same v22/v23 lesson as above: this
              // file is CacheFirst and never revalidates on its own, so an
              // already-installed reader would otherwise keep seeing (and
              // hearing) the duplicate indefinitely.
              // Bumped again to v26: 那/哪 confusion ("there" typo'd for
              // "where"), both scripts -- a reader flagged Genesis 3:9
              // ("你在那裡？" should ask "你在哪裡？"); a full scan for the
              // same "X在那裡？"/interrogative pattern (cross-checked
              // against the standard CUV text) turned up 45 more genuine
              // instances across both testaments, all fixed the same way.
              // 20 other "那裡？" matches were checked and left alone --
              // genuine "there" references inside a sentence that happens
              // to end in a question mark for an unrelated reason (e.g.
              // Genesis 18:29's "假若在那裡見有四十個怎麼樣呢？", about
              // Sodom, not asking "where").
              cacheName: "bible-text-v26",
              expiration: { maxEntries: 400, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            urlPattern: /\/insights\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              // Bumped to v2: the zh-hans insights content had the same
              // 著/着 particle bug as bible-text-v3 above.
              // Bumped again to v3: a few insights entries used the archaic
              // 大马色/居比路 place-name spellings -- see
              // scripts/fix-archaic-placenames.py.
              // Bumped again to v4: 该撒/該撒 (Caesar) fixed the same way,
              // plus one insights file (1ki) using 泰尔/泰爾 for Tyre
              // instead of the app's own 推罗/推羅 convention -- see
              // scripts/fix-tyre-stragglers.py.
              // Bumped again to v5 alongside bible-text-v8 (the missed
              // Traditional-Chinese Damascus fix).
              // Bumped again to v6: every one of the 5,945 AI-Insights
              // points in all 66 books was rewritten for clarity --
              // CacheFirst never re-checks the network once a URL is
              // cached, so a reader who'd already done the full offline
              // download before this project would otherwise keep seeing
              // the old pre-rewrite text forever.
              // Bumped again to v7: a routine audit found stray
              // simplified/traditional character leaks (里 for 裡, 于 for
              // 於, 系 for 繫) in a handful of zh-hant insights files
              // (gen, exo, num, 1ch) and 於 instead of 于 in a few
              // zh-hans ones (psa, pro, lev, mar).
              // Bumped again to v8: Revelation's and Job's commentary each
              // quoted a verse with a duplicated character ("他他") --
              // see bible-text-v16's note for the Revelation 3:20 case,
              // which this insights entry quotes directly; Job ch.37
              // point 4 had its own separate "與他他處" typo.
              // Bumped again to v9: 42 insights files used 西奈 for Mount
              // Sinai while scripture consistently uses 西乃 -- see
              // bible-book-intro-v3's note for the full cross-track count.
              // Bumped again to v10: 10 zh-hans insights files (41
              // occurrences) still had "甚么" instead of the Mainland
              // standard "什么" -- bible-text-v22's fix only touched
              // scripture text, missing this same OpenCC leftover in the
              // insights commentary. Reported by a reader after the
              // scripture fix went out -- see bible-devotional-v4's and
              // bible-characters-v13's notes for the same fix applied to
              // those two tracks.
              cacheName: "bible-insights-v10",
              // 66 books x 3 languages = 198 — maxEntries was also 200,
              // leaving almost no headroom before LRU eviction started
              // dropping already-cached books. Bumped for breathing room.
              expiration: { maxEntries: 260, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Widened to also match 1 Kings' temple-diagram JPEGs
            // (lib/maps.ts's getTempleDiagramUrl/Zh) -- same bucket, same
            // per-book illustration pattern as the SVG maps, just a
            // different file extension for a photographic image.
            urlPattern: /\/maps\/.*\.(svg|jpg)$/,
            handler: "CacheFirst",
            options: {
              // Bumped to v2: the 1 Kings map's artwork changed (Tyre and
              // the cedar-timber route added) — CacheFirst never re-checks
              // the network once a URL is cached, so a reader who'd already
              // opened that map would otherwise keep seeing the old version
              // forever. Renaming the bucket forces every client to re-fetch.
              // Bumped again to v3: the Acts map's Chinese label used the
              // archaic 居比路 spelling for Cyprus -- see
              // scripts/fix-archaic-placenames.py.
              // Bumped again to v4: the same map's simplified-Chinese Italy
              // label used 义大利 instead of the real Mainland standard
              // 意大利 -- see scripts/fix-italy-spelling.py.
              // Bumped again to v5: 1 Kings' temple-diagram pair was
              // swapped for the reader's own corrected reference images --
              // same URLs, different content, so this needed the same
              // forced re-fetch as the v2 bump above.
              cacheName: "bible-maps-v5",
              // 21 mapped books x 2 files (en + zh) = 42, plus 1 Kings'
              // extra temple-diagram pair = 44 — maxEntries was 60 already,
              // still has headroom.
              expiration: { maxEntries: 60, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Per-book intro (background + key points), one small combined
            // file per language — see lib/bookIntro.ts.
            urlPattern: /\/bookintro\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              // Bumped to v2 during the archaic-place-name audit (see
              // scripts/fix-archaic-placenames.py) on the assumption these
              // intros needed the same fix as the other content tracks --
              // double-checked afterward and they never actually contained
              // any of the affected spellings, so this bump turned out to
              // be unneeded. Left as v2 rather than reverted, since
              // reverting now would just be a second unnecessary bump.
              // Bumped again to v3: a place-name consistency audit found
              // 西奈 used for Mount Sinai across 54 files total (both
              // languages) in insights/explain/devotional/bookintro, where
              // scripture consistently uses 西乃 -- fixed to match
              // scripture, same approach as the character-bio fixes above.
              // bible-insights-v9, bible-explain-v6, bible-devotional-v3
              // bumped alongside this for the same reason.
              cacheName: "bible-book-intro-v3",
              expiration: { maxEntries: 10, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Whole-Bible search index (lib/search.ts, scripts/build-search-
            // index.mjs) — one compact file per version, fetched lazily the
            // first time Search opens rather than precached, same as the
            // scripture/insights/explain rules below.
            urlPattern: /\/search-index\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              // Bumped to v2 alongside bible-text-v2 above -- the index was
              // rebuilt from the corrected scripture text.
              // Bumped again to v3 alongside bible-text-v3.
              // Bumped again to v4 alongside bible-text-v5 (利巴嫩 ->
              // 黎巴嫩 fix) -- the index is built from the scripture text.
              // Bumped again to v5 alongside bible-text-v6.
              // Bumped again to v6 alongside bible-text-v7.
              // Bumped again to v7 alongside bible-text-v8.
              // Bumped again to v8 alongside bible-text-v9.
              // Bumped again to v9 alongside bible-text-v10 and -v11.
              // Bumped again to v10 alongside bible-text-v14.
              // Bumped again to v11 alongside bible-text-v22 -- this index
              // had gone stale across every bible-text fix from v15 through
              // v22 (nobody had re-run scripts/build-search-index.mjs since
              // v14), so Search was serving pre-fix text (Daniel 2:1, the
              // Chinese punctuation audit, the mojibake/Acts/Psalm fixes,
              // and 甚么->什么) even though the book-reading view itself was
              // already correct. Regenerated from the current source files;
              // en/zh-hant/zh-hans changed, web didn't (nothing in web was
              // touched across those fixes).
              // Bumped again to v12 alongside bible-text-v24 (镕->熔,
              // zh-hans only). Regenerated from the current source files.
              // Bumped again to v13 alongside bible-text-v25 (Ecclesiastes
              // 7:1's duplicate-的 typo). Regenerated from the current
              // source files.
              // Bumped again to v14 alongside bible-text-v26 (那/哪 fixes).
              // Regenerated from the current source files.
              cacheName: "bible-search-index-v14",
              expiration: { maxEntries: 10, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Per-verse read-aloud-only pronunciation overrides (lib/
            // speechOverrides.ts, scripts/generate-speech-overrides.py) --
            // fifty-nine Chinese polyphone/pronunciation characters
            // disambiguated so far; see that script's own module docstring for the full
            // list and reasoning. Sparse (only zh-hant/zh-hans exist; en/web 404, handled
            // gracefully there), fetched lazily the first time the chapter
            // player actually starts reading a chapter, same lazy-CacheFirst
            // pattern as the search index above -- and for the same reason
            // that one needed its own cache name bumped independently of
            // bible-text-vN: this file is generated FROM the scripture text
            // but isn't the scripture text itself, so a future scripture fix
            // won't automatically regenerate or re-cache it either.
            // Bumped to v2: the generator wasn't handling the ~15 books
            // split across 2-3 files (gen-1/2/3.json etc.) correctly -- each
            // file's own chapter numbering restarted at 1 instead of
            // continuing from where the previous part left off, so e.g.
            // Genesis's real chapters 35-41 (from gen-3.json) silently
            // overwrote its real chapters 1-7's entries. Reported by a
            // reader as wrong audio between Genesis 1:6 and 1:7 -- see
            // scripts/generate-speech-overrides.py's own comment on this.
            // Bumped to v3: a reader reported 得/地 (another pair of common
            // polyphones, same class of bug as 為/为) still reading wrong,
            // and separately that 我兒/我儿 ("my son", a frequent vocative in
            // Proverbs and the patriarch narratives) sounded clipped/
            // swallowed -- likely AVSpeechSynthesizer misapplying erhua
            // reduction to a standalone 兒/儿 that isn't actually an erhua
            // suffix. See scripts/generate-speech-overrides.py's own comments
            // on all three.
            // Bumped to v4: 長/长 ("cháng" vs "zhǎng") -- a fourth common
            // polyphone a reader found misread (e.g. "必年長日久", Proverbs
            // 28:16, read with the wrong "zhǎng" sense instead of "cháng").
            // Bumped to v5: 覺/觉 ("jué" vs "jiào") -- a reader flagged
            // "覺得" (Ecclesiastes 3:18). Unlike 得/地/長/长, every one of
            // this character's 111 occurrences is classified and
            // substituted, not just the minority -- see
            // scripts/generate-speech-overrides.py's own note on why.
            // Bumped to v6: a reader asked for 差/惡(恶)/行 to be checked,
            // and separately reported 得 ("dé" vs toneless "de") still
            // sounding wrong often despite the v3 fix -- it needed a much
            // broader "V得C" potential-complement rule, not just a closed
            // compound whitelist. See scripts/generate-speech-overrides.py's
            // own notes on all four.
            // Bumped to v7: a reader asked for a broader proactive sweep
            // instead of flagging characters one at a time -- twenty-one
            // more common Mandarin polyphones checked against this
            // corpus's own real occurrence counts, nineteen of them
            // warranting a fix (two, 給/给 and 傳/传, were investigated and
            // deliberately left alone). See
            // scripts/generate-speech-overrides.py's own module docstring
            // for the full list and reasoning.
            // Bumped to v8: the same reader asked whether that sweep covered
            // every polyphone in the whole Bible, got an honest "no" (it was
            // a ~53-character working list, not an exhaustive reference),
            // and asked for another sweep -- 空 ("kòng" vs "kōng") and 磨
            // ("mò" vs "mó") both warranted a fix; 冠 was also checked and
            // found to need none (zero genuine "guàn" occurrences in this
            // corpus). See scripts/generate-speech-overrides.py's own
            // module docstring and comments for the full reasoning.
            // Bumped to v9: a third sweep of the same ~53-character working
            // list -- eleven more characters warranted a fix (參/参, 奔,
            // 塞, 倒, 撒, 禁, 解, 便, 扎, 嚼, 哄); 露, 折, 悶/闷, and 混 were
            // checked and found to need none. 撒 ("sǎ" vs "sā") needed
            // particular care: well over 2000 of its 2440 occurrences are a
            // syllable inside Bible proper nouns (耶路撒冷 Jerusalem, 撒母耳
            // Samuel, 以撒 Isaac, and more), all correctly read "sā" by
            // default -- the genuine "sǎ" minority is only 撒種/撒种 "to
            // sow" and 撒鹽/撒盐 "to sprinkle salt". See
            // scripts/generate-speech-overrides.py's own module docstring
            // and comments for the full reasoning.
            // Bumped to v10: three more characters (斗, 占, 脏) found while
            // checking a batch the same reader asked about directly, all
            // the same zh-hans-only merge shape as 只/扎/哄 -- zh-hant
            // keeps each pair unambiguous via two separate characters
            // (鬥/斗, 佔/占, 臟/髒), zh-hans merges each pair into one
            // glyph. See scripts/generate-speech-overrides.py's own module
            // docstring and comments for the full reasoning.
            // Bumped to v11: six more characters from the rest of that
            // same candidate batch (擔/担, 盛, 圈, 縫/缝, 興/兴, 量) --
            // 圈's own fix needed particular care: 羊圈 "sheepfold" turned
            // out to be "juàn", not "quān", confirmed against standard
            // dictionaries. 畜 and 切 were also checked in this round and
            // declined (畜 has no genuine alternate reading in this
            // corpus; 切's real minority has no safe substitute
            // character available). See scripts/generate-speech-
            // overrides.py's own module docstring and comments for the
            // full reasoning.
            // Bumped to v12: a reader reported 長/长 still sounding wrong
            // in places -- a full re-audit found and fixed four more
            // genuine "cháng" patterns the original fix had missed (長
            // 處/长处, 長衣/长衣, 甚長/甚长, 很長/很长, 拖長/拖长, plus two
            // rare one-off phrases). The same pass also found a different
            // kind of bug: 儹 ("zǎn", always in 積儹/积儹 "to lay up
            // treasure", Matthew 6:19,20 and James 5:3) is a rare archaic
            // variant character this app's real TTS voices apparently
            // can't read, substituted with the modern standard character
            // for the same word. See scripts/generate-speech-
            // overrides.py's own module docstring and comments for the
            // full reasoning.
            // Bumped to v13: no character-list change, just a regeneration
            // after bible-text-v24's 镕->熔 fix (Psalm 22:14, Ezekiel 22:22,
            // Ezekiel 24:11 each had a stale speech-text entry still
            // quoting the old character).
            // Bumped to v14: a reader flagged 難/难 directly (急難/急难,
            // Psalm 22:11) -- genuinely bidirectional like 倒/縫/缝/量, 487
            // occurrences, 256 nàn / 172 nán / 59 proper-noun. UNLIKE every
            // other character in this file, the nàn substitute (婻) is an
            // obscure name-only character that hasn't been confirmed
            // against a real OS TTS voice -- no common, everyday
            // single-character homophone exists for this reading in
            // standard Mandarin at all. Worth a direct listen test on
            // Psalm 22:11 before trusting this one -- confirmed sounding
            // correct on a real device before this shipped. See
            // scripts/generate-speech-overrides.py's own module docstring
            // and classify_nan's own comment for the full reasoning.
            // Bumped to v15: a sixth, systematic sweep checking a broad
            // set of common Mandarin polyphones against this corpus's own
            // real occurrence counts -- five more warranted a fix (看, 樂/
            // 乐, 處/处, 挑, 累). See scripts/generate-speech-overrides.py's
            // own module docstring and comments for the full reasoning.
            // Bumped to v16: a reader reported Psalm 36:1 ("耶和華的僕人"/
            // "耶和华的仆人") sounding wrong. Found a new zh-hans-only
            // merge bug: 僕 (pú, servant) and 仆 (pū, fall) are two
            // separate characters in zh-hant but merge into one, 仆, in
            // zh-hans. Both readings are substituted explicitly (nothing
            // left as an unmarked default), since the reported verse was
            // specifically the majority/default reading, not the rare one.
            // See scripts/generate-speech-overrides.py's own classify_pu
            // comment for the full reasoning, including a false-positive
            // guard for 臣僕到/臣仆到.
            // Bumped to v17: the same reader also reported 長/长 itself
            // still sounding wrong at Psalm 36:1, in 伶長/伶长 ("choir
            // director", a Psalm-heading title, 57 occurrences) --
            // classify_chang already defaults this correctly to "zhǎng"
            // (confirmed against pypinyin), but apparently not safely
            // enough for a real device voice to get right on its own, the
            // same lesson as 僕/仆 just above. Now substituted explicitly
            // rather than left as an unmarked default. See
            // scripts/generate-speech-overrides.py's own
            // LING_ZHANG_PRECEDING comment for the full reasoning.
            // Bumped to v18: this CacheFirst strategy means an already-
            // installed PWA never re-fetches this file on its own (1-year
            // expiration, no revalidation) -- it only updates when the
            // cache NAME itself changes, which is exactly this bump. A
            // long string of polyphone fixes had shipped to the server
            // since v17 without ever reaching already-installed readers,
            // caught when one reported still hearing 祂 (a divine-pronoun
            // character, not a heteronym itself, but apparently unknown to
            // some real device voices, the same failure mode as 婻) read
            // wrong even after the fix was confirmed live on the server.
            // This single bump flushes everything accumulated since v17:
            // 的確/的确, 供給/供给, 難/难 (要求/切成·切開/甚麼 one-offs),
            // 流血, 削 (刀削), 落下/落了, 水分, X似, 乘/鑽, 幾乎/几乎,
            // 一載/二載/半載, 模樣/模样, 耶和華/耶穌 (zh-hant, 7,432
            // verses), 答應/測度/抹牆/背負/嘔吐, 舍, 卷/供/少/更/干, 好,
            // 蒙著/蒙着, 乾, 藉 (both scripts, 565 verses), 窺伺, 彷, 沒/
            // 没, 調/调, 彈/弹, 稱, 仔, 好惡/好恶, 肚, 把, 了結/了结,
            // 過分/應分, 磨麵/磨面, 將帥/将帅, 鉈/铊, 剝/剥, 監/监, 散居,
            // 片子, 釘住, and 祂 itself (3,800 occurrences each script).
            // Bumped to v19: a reader reported 干/得/长 still sounding wrong
            // in places. 干/干 (zh-hans only) had never actually been
            // classified at all -- the whole substitution loop, and even
            // the verse-level skip check, were accidentally zh-hant-only,
            // so zh-hans silently fell back to pypinyin's raw per-word
            // default for every occurrence. Fixed (299 of 341 occurrences
            // substituted to 甘, 42 left correctly alone -- genuine gàn
            // words and proper-name transliterations). 得 got 25 more
            // V得C-shape complement verbs/adjectives (追/救/解/造/銲/磨/
            // 砸/打/高/穿) plus a small "Adj得多" comparative-phrase list,
            // on top of the existing rule. 长/長 got 9 more one-off cháng
            // readings (太長/至長/過長/其長/翎毛長/比地長/生命不長, plus a
            // 長、寬 enumeration-comma variant of the existing 長寬 fix).
            urlPattern: /\/speech-text\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              cacheName: "bible-speech-overrides-v19",
              expiration: { maxEntries: 10, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Second AI-explanation track (lib/explain.ts), now covering all
            // 66 books in all 3 languages and included in the bulk offline
            // manifest (see lib/bulkOfflineDownload.ts).
            urlPattern: /\/explain\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              // Bumped to v2 -- a couple of Genesis entries had a wording
              // fix (形象 -> 形像) land after some readers had already
              // cached the old text.
              // 66 books x 3 languages = 198 — maxEntries was 200, leaving
              // almost no headroom; bumped alongside bible-insights-v2.
              // Bumped again to v3 alongside bible-insights-v3.
              // Bumped again to v5: a routine audit found a stray 于
              // instead of 於 in one zh-hant file (exo).
              // Bumped again to v6: 8 files used 西奈 for Mount Sinai
              // where scripture uses 西乃 -- see bible-book-intro-v3's
              // note for the full cross-track fix.
              cacheName: "bible-explain-v6",
              expiration: { maxEntries: 260, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Devotional tab (lib/devotional.ts) — all 66 books populated
            // in all 3 languages. maxEntries sized with headroom above the
            // full 66 books x 3 languages = 198 files, same pattern as
            // bible-explain.
            urlPattern: /\/devotional\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              // Bumped to v2: a routine audit found a stray 於 instead of
              // 于 in one zh-hans file (gen, exo).
              // Bumped again to v3: 2 files used 西奈 for Mount Sinai
              // where scripture uses 西乃 -- see bible-book-intro-v3's
              // note for the full cross-track fix.
              // Bumped again to v4: 1 zh-hans file (hag) still had "甚么"
              // instead of "什么" -- see bible-insights-v10's note.
              cacheName: "bible-devotional-v4",
              expiration: { maxEntries: 260, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Character bios + per-book appearance manifests
            // (lib/characters.ts), now covering every named individual in
            // every book of the Bible — included in the bulk offline
            // manifest via lib/bulkOfflineDownload.ts's runtime discovery
            // (character ids aren't enumerable from the book list alone,
            // unlike every other track above, so they're read out of each
            // book's own appearance manifest at download time).
            urlPattern: /\/characters\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              // 684 character ids x 3 languages + 66 appearance manifests
              // = 2,118 — maxEntries was 200, so the vast majority of
              // bios were being evicted under LRU almost as soon as they
              // were cached. Bumped with generous headroom for more
              // characters to be added over time.
              //
              // Bumped to v2: bios were written incrementally, book by
              // book, over several days — e.g. David's own bio started as
              // a two-sentence stub (his mention in Ruth's closing
              // genealogy) when Ruth shipped, then was rewritten and
              // expanded repeatedly as 1-2 Samuel, 1 Chronicles, and 1
              // Kings were added. CacheFirst never re-checks the network
              // once a URL is cached, so a reader who opened a character's
              // bio early (while a book covering them was still being
              // built out) would keep seeing that old, incomplete version
              // forever — same class of bug already hit and fixed for
              // bible-text and bible-insights/explain above. Renaming the
              // bucket forces every client to re-fetch fresh.
              //
              // Bumped to v3: Solomon's and Adoram's bios used the archaic
              // 利巴嫩 spelling for Lebanon -- see scripts/fix-lebanon-spelling.py.
              //
              // Bumped to v4: many more bios had a mix of archaic/modern
              // spellings for the same place (e.g. some used 大马色, others
              // 大马士革, for Damascus) -- see scripts/fix-archaic-placenames.py.
              //
              // Bumped to v5: 该撒/該撒 (Caesar) fixed the same way.
              //
              // Bumped to v6: v4's Damascus fix missed every Traditional
              // Chinese bio (大馬色, the traditional 馬 character) -- see
              // bible-text-v8's note above.
              //
              // Bumped to v7: Julius's bio used 意大利 for "Italy" while
              // every other zh-hant file in this app uses 義大利 -- see
              // scripts/fix-italy-spelling.py.
              //
              // Bumped to v8: a routine audit found stray 于 instead of 於
              // in 3 zh-hant bios (moab, benammi, david).
              //
              // Bumped to v9: 3 bios' own name field/bio text didn't match
              // how scripture spells the same person -- Ephron (zh-hant
              // only: 以弗侖 -> 以弗崙), Damaris (both languages: 大馬里/
              // 大马里 -> 大馬哩/大马哩), and both Alexanders (both
              // languages: 亞歷山大/亚历山大 -> 亞力山大/亚力山大, matching
              // Acts 19 and 1-2 Timothy).
              //
              // Bumped to v10: 4 more bios (both languages, 8 files) had
              // the same name-vs-scripture mismatch -- Aeneas (埃尼亞/
              // 埃尼亚 -> 以尼雅, Acts 9:32-35), Apelles (阿比利 -> 亞比利/
              // 亚比利, Romans 16:10), Junia (猶妮亞/犹妮亚 -> 猶尼亞/
              // 犹尼亚, Romans 16:7), Patrobas (帕羅巴/帕罗巴 -> 八羅巴/
              // 八罗巴, Romans 16:14).
              //
              // Bumped to v11: 5 more bios had the same name-vs-scripture
              // mismatch -- Hermogenes (基模根 -> 黑摩其尼, 2 Tim 1:15),
              // Jambres (姜伯利 -> 佯庇, 2 Tim 3:8), Tertullus (帖土羅/
              // 帖土罗 -> 帖士羅/帖士罗, a single-character 土/士 typo,
              // Acts 24:1), Artemas (亞帕底/亚帕底 -> 亞提馬/亚提马,
              // Titus 3:12), Blastus (巴斯都 -> 伯拉斯都, Acts 12:20).
              //
              // Bumped to v12: 14 bios per language referenced "約但/约但"
              // (archaic Jordan spelling) in their own bio text -- updated
              // to "約旦/约旦" alongside bible-text-v18's scripture fix.
              //
              // Bumped to v13: 16 zh-hans bios (26 occurrences) still had
              // "甚么" instead of "什么" -- see bible-insights-v10's note.
              cacheName: "bible-characters-v13",
              expiration: { maxEntries: 3000, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Cross-references (lib/crossrefs.ts) — one file per book,
            // language-independent (verse-address pairs, not translated
            // prose), so unlike every content track above this is never
            // multiplied by translation/language.
            urlPattern: /\/crossrefs\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              cacheName: "bible-crossrefs-v1",
              expiration: { maxEntries: 100, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
          {
            // Strong's word-study (lib/strongs.ts) — KJV only, one small
            // shared lexicon file plus one per-book tag file (66 books),
            // same per-book convention as crossrefs above. maxEntries 100
            // covers all 67 files with headroom, matching crossrefs' own.
            urlPattern: /\/strongs\/.*\.json$/,
            handler: "CacheFirst",
            options: {
              cacheName: "bible-strongs-v2",
              expiration: { maxEntries: 100, maxAgeSeconds: 60 * 60 * 24 * 365 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
        ],
      },
    }),
  ],
});
