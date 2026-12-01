# 《三命通会》 in Simplified Chinese

`simplified/` holds the twelve juan in Simplified Chinese, converted from the Siku Quanshu transcription in `source/`, for readers of Simplified Chinese. The Chinese reader at reader.eightchord.com reads it from here. `source/` is unchanged.

The founder decided on 1 December 2026: the Chinese reader shows the original text in Simplified characters, converted with care so that it matches the app (my.eightchord.com) and the canon's quotations, which write 《三命通会》, not 三命通會. A classical text does not convert one to one in places (后/後, 干/乾/幹, 余/餘, 发/髮), so the result is checked against the Siku text rather than taken from a converter on trust, and classical variant characters stay only where the meaning needs them.

## What changes and what does not

- **Character for character.** Every character of a juan becomes exactly one character. Nothing is added, removed or reordered, and no punctuation is added: the Siku text has none, and the Simplified text has none. Besides the script, only the recorded corrections below change a character.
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
| `conversion/corrections.tsv` | The 1,111 places where the transcription's confusion of 戍 and 戌, or of 巳, 已 and 己, is corrected |
| `conversion/doubtful.tsv` | The 58 places read and left as transcribed |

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

## Corrected

The founder decided on 1 December 2026 that this text corrects the transcription's certain confusions of 戍 for 戌, and of 巳, 已 and 己 for one another. A place is corrected only where the context and the Siku reading settle it, and each correction is recorded; anything doubtful stays as transcribed and is listed. `source/` keeps every one of them as transcribed.

| Written | Read | Places | Where, for example |
| --- | --- | ---: | --- |
| 戍 | 戌 | 62 | The branch: 寅午戍, 辰戍丑未, 九月建戍, 甲戍 in a pillar |
| 巳 | 己 | 690 | The stem: 戊巳 (戊己), 甲巳 (甲己), 巳土 (己土), 巳祿在午, 巳亥 in a list of pillars, 巳日 in a day-and-hour heading, 六巳日 in the section on the 己 days, 丁為官巳為印, 巳以甲為官 |
| 已 | 己 | 85 | 已亥 among pillars, 戊已, 午中有已祿, 甲得已合為財, 六已日 |
| 已 | 巳 | 52 | 已屬蛇, 已中丙戊, 金生於已, 丁已 in a pillar, 已酉丑, 入已午則逢火煉 |
| 己 | 巳 | 182 | 己酉丑, 寅申己亥, 南方己午火, 戊祿己, 丙火其禄在己 |
| 巳 | 已 | 33 | 而巳 ending a sentence, 生生不巳, 氣巳發生, 福氣巳過, 形體巳殘 |
| 己 | 已 | 7 | 物己成齊, 己成之土, 審己發未發, 若命己見水 |

Each place was found by the context it stands in and then read in its sentence. A stem pair (戊己, 甲己), Ji Earth, a pillar in a list or a chart, the day of a day-and-hour heading, a stem's role (己為官), a run of branches (巳午未), the stems hidden in 巳 (巳中丙戊庚), and a sentence where 已, already, is the only reading: each of these settles the character. In a chart the stems check one another: a year's stem fixes the stem of each month, and a day's the stem of each hour, so 巳亥 甲戌 乙亥 癸未 can only begin with 己亥. A second reading went through every place the first search had left unsettled, every 己 it had kept as a pillar, every 己 still written before 子, 寅, 辰, 午, 申 or 戌, every 已 beside a stem or a branch and every 巳 after a yang stem, none of which is a pillar, and the sections on the six 己 days, where 巳日 and 六巳日 stand for 己日. The English translation's notes, which compare the *Gujin Tushu Jicheng*, normalize the same confusions (juan one, note 18). Every place of these confusions that a note names was checked against it, and this text reads each the same way, among them some forty the search had missed or left open, such as 甲時己時 (juan two, note 87) and the two 巳 of 二巳通看 (juan nine, note 16). Where a note leaves the reading open, as with 甲巳生 (juan seven, note 243), the place is listed as doubtful.

Not every candidate is an error. 謫戍 and 遣戍, banishment to garrison duty, are 戍 rightly (16 places). 巳 written beside 戊 in a list of each stem's Lu (甲寅丁午戊巳己午) is the branch, as is 拱巳祿, and 己 before a yang branch is often the stem (戊己辰戌丑未, 甲己子午, 戊向猴己午). 乙巳, 丁巳 and 辛巳 are pillars, and 巳酉丑 is the triad.

- `conversion/corrections.tsv`: the 1,111 corrections, each with the characters around it that find it alone in its juan, and the reason.
- `conversion/doubtful.tsv`: 58 places read and left as transcribed, with what each might be. Four are 戍: three where the intended character is the stem 戊 (戍癸, 甲戍庚), outside the decided correction, and 假文革戍. The rest are 巳, 已 or 己 in sentences that do not settle them, such as 戊巳己午, a stem with its Lu or the pair 戊己 beside the branches, and 巳亥 in a list of pillars, which may be 己亥 or 乙亥.

The search reached these contexts, not every sentence, so a confusion elsewhere may remain as transcribed. Other errors of the transcription are outside the decided correction and stay. Among them are 戌 or 戍 for the stem 戊 (寅午戊巳未, 戍癸), 巳 for 乙 (井泉巳酉 for 乙酉, as the translation's juan one note 86 explains), 已 for 乙 (戊用已夫, where the *Gujin Tushu Jicheng* has 乙; juan seven, note 87), 且 for 巳 (二且刑煞; juan twelve, note 207), 丑屬午 for 丑屬牛, 畫夜 for 晝夜, and 沽水 for 活水.

## Checks

`python3 tools/simplify.py --check` rebuilds the text from `source/` and the tables and fails if `simplified/` differs. The conversion itself stops, rather than guess, when:

- a character of the source is in none of the tables;
- a context rule matches a different number of places than recorded, or two rules match the same place;
- a juan's length changes, or any markup, comment or glyph description changes;
- a correction does not find its place exactly once, falls in markup or where a context rule applies, or is anything but 戍 to 戌 or one of 巳, 已 and 己 to another;
- a doubtful place is not found exactly once, is listed twice, or is also corrected.

The result was also compared, place by place, with OpenCC's own conversion (its characters and phrases) and with the Hant-Hans transform of ICU in macOS. Every difference is one of the decisions above. Besides the variant forms that neither converts, OpenCC would have written 95 of the qián 乾 as 干 and 沈思孝 as 沉思孝, and ICU writes every 俱 as 具.

This is a careful conversion with recorded corrections, not a critical edition: nobody who reads classical Chinese has reviewed it line by line yet.
