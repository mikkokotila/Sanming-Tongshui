# 《三命通会》 in Simplified Chinese

`simplified/` holds the twelve juan in Simplified Chinese, converted from the Siku Quanshu transcription in `source/`, for readers of Simplified Chinese. The Chinese reader at reader.eightchord.com reads it from here. `source/` is unchanged.

The founder decided on 1 December 2026: the Chinese reader shows the original text in Simplified characters, converted with care so that it matches the app (my.eightchord.com) and the canon's quotations, which write 《三命通会》, not 三命通會. A classical text does not convert one to one in places (后/後, 干/乾/幹, 余/餘, 发/髮), so the result is checked against the Siku text rather than taken from a converter on trust, and classical variant characters stay only where the meaning needs them.

## What changes and what does not

- **Character for character.** Every character of a juan becomes exactly one character. Nothing is added, removed or reordered, and no punctuation is added: the Siku text has none, and the Simplified text has none.
- **Unchanged:** the structure, headings, line breaks, the 〈…〉 notes, the HTML comments, the 126 glyph images and their descriptions (the images show the source's glyphs).
- **The front matter** names the source file and its SHA-256 checksum, and points here.

## How each character was decided

The source has 3,964 distinct characters in 433,837 places. Each was classified against two references, then decided; `conversion/` records every decision.

- OpenCC 1.4.2, `data/dictionary/TSCharacters.txt` and `TSPhrases.txt` at commit 025f371dc76b598d77384fbdab90c937471844d8 (SHA-256 `737c21c6…5d925` and `362fa1b9…cb1f`).
- Unicode's Unihan database 18.0.0: the 8,105 characters of the 2013 Table of General Standard Chinese Characters (通用规范汉字表, field `kTGHZ2013`) and the variant fields (`Unihan.zip`, SHA-256 `4c93ea9c…d43e`).

| File | What it holds |
| --- | --- |
| `conversion/characters.tsv` | The 1,683 characters that change, or that need a decision: target, kind, occurrences and the reason where one is needed |
| `conversion/contexts.tsv` | The 59 rules for characters whose Simplified form depends on the passage, each with the number of places it must match |
| `conversion/unchanged.txt` | The 2,281 characters that are the same in both scripts and are in the 2013 table |

| Kind | Characters | Places | What it means |
| --- | ---: | ---: | --- |
| standard | 1,185 | 89,485 | The Simplified form in the 2013 table, as OpenCC gives it (為→为, 運→运, 祿→禄, 衝→冲) |
| variant | 391 | 8,994 | A classical variant form normalized to the standard character (尅→克 1,374 times, 夘→卯 645, 刼→劫 512, 隂→阴 431, 徳→德 381, 㑹→会 307, 㓙/㐫→凶 486) |
| taboo | 3 | 88 | A Qing taboo form, written without its last stroke, restored: 𤣥→玄, 𢎞→弘 (弘治), 𦙍→胤 (張佳胤) |
| context | 17 | 893 | Decided place by place; see below |
| kept | 87 | 129 | Left as the source has it; see below |

Some variant forms are not what a converter or Unihan would suggest, and each was read in context: the transcription types 叚 for the Siku form of 段 (此一叚, 大叚), 榖 for 穀 (榖雨 is the solar term 谷雨), 邜 and 夘 for 卯, 䑕 for 鼠 (子屬䑕), 兊 for 兑 and 㢲 for 巽 (the trigrams), 䘵 for 祿 (庚䘵到申) and 兙 for 克. `characters.tsv` gives the reason beside each.

### Decided place by place

| Character | Places | Decision |
| --- | ---: | --- |
| 乾 | 163 | 142 stay 乾: the trigram, heaven, the male chart, 乾隆 and the name 王象乾. 21 mean dry and are 干 (乾濕, 乾燥, 乾枯, 乾涸, 外强中乾…). OpenCC alone would have written 95 of the 142 as 干. |
| 幹 | 25 | 22 are 干 (枝幹, 才幹, 幹蠱). 3 stay 幹, where the text explains 干 (stem) by 幹 (trunk): 夫干猶木之幹 (twice) and 干，幹也. |
| 閒 | 67 | 64 are 闲 (閒神, 清閒, 等閒). 3 mean between and are 间 (混融而無閒, 勢得其閒, 一有閒侵). |
| 沈 | 59 | 39 stay 沈: the surname (沈芝 14 times, 沈足, and 20 names in the example charts, among them 沈思孝, which OpenCC would make 沉思孝) and the station 實沈 (4). 20 mean to sink and are 沉 (沈潛, 沈淪, 沈埋, 金沈). |
| 覆 | 54 | 22 are 反复; 32 stay 覆 (覆燈火, 覆載, 傾覆, 翻覆). |
| 著 | 39 | 36 stay 著 (to write, record or be manifest, and the year name 著雍). 3 are 着 (著意, 逄著, 加臨著). |
| 藉 | 37 | 29 are 借 (to rely on). 8 stay 藉: 狼藉 (5), 蘊藉 (2) and the Yijing's 藉用白茅. |
| 鍾 | 35 | 33 are 钟 (pitch pipes, bells, measures, to gather). 2 personal names are 锺, as the 2013 table has it for names. |
| 陞 | 24 | 22 are 升 (promotion). 2 personal names keep 陞 (孫陞, 謝陞). |
| 徵 | 11 | 6 keep 徵, the note zhi (火徵, 宫商角徵羽, 壬癸徵火). 5 are 征 (sign, evidence, to summon, and the name 袁福徵). |
| 餘 | 328 | 313 are 余, as in the canon (余气). 15 are 馀, where 余 would read as I, which the compiler writes himself (余則未曉, 以余論之): 餘以類推 and 餘則. |
| 醜 | 29 | 27 are 丑 (九醜, 醜貌). 2 keep 醜, where 丑 would read as the branch (隨刑醜, 僧道醜). |
| 燿 | 6 | 4 personal names keep 燿; 熠燿 and 照燿 are 耀. |
| 讐 | 9 | 7 are 仇; 仇讐 is 仇雠 (2). |
| 祇, 彊, 濬 | 7 | 地祇 keeps 祇, the other is 只. 彊圉 is 强圉, 邉彊 is 边疆. 源濬 is 浚; the names 凃宗濬 and 丘濬 keep 濬. |

### Kept as the source has it

Eighty-seven characters outside the 2013 table stay as they are, 129 places in all:

- Rare characters with no standard equivalent: 迍, 邅, 禨, 殢, 刓, 簦, 斨, 搢, 泆, 尫, 籯, 痁, 齄, 歔, 慓, 睆, 躘, 爇, 鄐.
- Terms of their own: 黓 (玄黓) and 涒 (涒灘), the Erya names of years, 黅 (黅天) and 炁 (木炁, the qi of the astrological stars).
- Characters in personal names in the example charts (忬, 濙, 燝, 柟, 瑊, 琁, 𤥣 and others), and readings too uncertain to change (𣷉, 𣺌, 𦕈 and others).
- Places where the transcription has a character that the meaning does not fit and the standard form would only move it further away: 陜 (陜西人, which 狭 would not read as Shaanxi), 攴 (月攴, perhaps 支), 泿 (滚泿桃花, usually 滚浪), 丅, 冇, 㐅, 啇, 涚, 盻.

Two Simplified forms that OpenCC gives are outside the 2013 table and are kept: 瞆 (瞶) and 铓 (鋩). Five characters of the 2013 table lie outside Unicode's basic plane (𫄸, 𫐐, 𫓧, 𬘡, 𬮱), as do 25 of the kept characters; a reader's fonts may lack some of them, as they may lack the same characters in `source/`.

## Not corrected

The conversion changes the script, not the text. The transcription's own errors stay, as `README.md` says of `source/`, and correcting them would be a separate step. Among them:

- 戍 for the branch 戌, 82 times (寅午戍 for 寅午戌).
- 巳, 已 and 己 for one another (辰屬龍已屬蛇; 其禄在己巳為爐冶之火, where the 祿 of 丙 is in 巳).
- 丑屬午 for 丑屬牛, 畫夜 for 晝夜, 沽水 for 活水.

## Checks

`python3 tools/simplify.py --check` rebuilds the text from `source/` and the tables and fails if `simplified/` differs. The conversion itself stops, rather than guess, when:

- a character of the source is in none of the tables;
- a context rule matches a different number of places than recorded, or two rules match the same place;
- a juan's length changes, or any markup, comment or glyph description changes.

The result was also compared, place by place, with OpenCC's own conversion (its characters and phrases) and with the Hant-Hans transform of ICU in macOS. Every difference is one of the decisions above. Besides the variant forms that neither converts, OpenCC would have written 95 of the qián 乾 as 干 and 沈思孝 as 沉思孝, and ICU writes every 俱 as 具.

This is a careful conversion, not an edition: nobody who reads classical Chinese has reviewed it line by line yet.
