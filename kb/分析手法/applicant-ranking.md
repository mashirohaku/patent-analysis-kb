---
id: applicant-ranking
title: 出願人ランキングとシェア
title_en: Applicant Ranking and Share
type: 分析手法
stage: [分析, 解釈]
purpose: [経営戦略, 事業開発, 投資・提携]
level: 入門
tags: [競合分析, 出願動向, 統計, 可視化]
origin: 特許分析の基本手法として広く普及（特定の提唱者なし）
related: [applicant-name-normalization, portfolio-analysis, count-is-not-value, applicant-change, family-double-counting, epo-iea-batteries-2020, jpo-ai-inventions-survey, uspto-inventing-ai-2020, wipo-ai-trends-2019, wipo-genai-landscape-2024, wipo-plr-collection]
sources:
  - title: The WIPO Patent Analytics Handbook (Paul Oldham, 2022)
    url: https://wipo-analytics.github.io/handbook/
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  requires: [applicant-name-normalization]
  precedes: [portfolio-analysis]
  limited_by: [count-is-not-value, applicant-change, family-double-counting]
  demonstrated_by: [epo-iea-batteries-2020, jpo-ai-inventions-survey, uspto-inventing-ai-2020, wipo-ai-trends-2019, wipo-genai-landscape-2024, wipo-plr-collection]
method:
  questions: [この分野の主要プレイヤーは誰か, 上位の数者に出願が集中しているか, 直近で伸びている新規参入者は誰か, 期間ごとに勢力の交代が起きているか]
  input:
    required: [母集団の文献ごとの出願人・権利者名]
    optional: [出願日（期間で区切るため）, ファミリーの単位, 登録の有無]
  output: [出願人ごとの件数表とシェア, 上位 10〜20 者の棒グラフ, 期間ごとの順位の変化]
  suitable_for: [競合の洗い出し, 提携先・買収先の候補探し, 分野の集中度の把握]
  unsuitable_for: [件数の多さから出願人の強さや価値を断定すること, 公開前の直近の出願の把握]
  quality_checks: [名寄せで表記ゆれと旧社名がそろっているか, 数える単位を決めて報告に明記したか, 子会社・合併・譲渡で出願人が変わっていないか, 国を混ぜずに比べているか]
  human_judgment: [数える単位（出願・ファミリー・登録）の選び方, 共同出願を各者に数えるか按分するか, グループ単位に束ねるかどうか, 期間の区切り方]
---
# 出願人ランキングとシェア

## 概要

ある技術分野の母集団で、どの企業・大学・研究機関が何件出願しているかを数え、多い順に並べて全体に占める割合（シェア）を出す手法である。誰がその分野の主要プレイヤーかを最初に押さえるために使う。特許分析の中でもっとも基本的で、報告書の最初の図になることが多い。

## 使う場面

- 競合の洗い出し：自社の技術テーマに誰が参入しているかを見る。
- 提携先・買収先の候補探し：件数は少なくても直近で伸びている新規参入者を拾う。
- 分野の集中度の把握：上位 5 社で 8 割を占めるのか、多数が分散しているのか。

## 進め方

1. 母集団（検索で集めた特許文献）を用意し、出願人・権利者の列を取り出す。入力は文献ごとの出願人名、出力は出願人ごとの件数表と棒グラフである。
2. 出願人の名寄せを行う。表記ゆれ（株式会社の前置・後置、英語名と日本語名、旧社名）を同一にそろえる。ここを省くと順位が崩れる。
3. 数える単位を決める。出願件数、ファミリー（同一発明の複数国出願）単位、登録件数のどれかを選び、報告書に明記する。共同出願は、各出願人に 1 件ずつ数える方式と、人数で按分する方式がある。
4. 件数順に並べ、シェア（その出願人の件数 ÷ 母集団全体の件数）を計算する。上位 10〜20 者を棒グラフにするのが一般的である。
5. 期間で区切って（例: 5 年ごと）順位の変化を見る。直近の件数と全期間の件数の両方を出すと、新旧の勢力交代が分かる。

## 具体例

（架空の例）全固体電池の母集団 1,000 件で、A 社 120 件、B 社 90 件、C 大学 40 件だったとする。シェアは A 社 12%、B 社 9%、C 大学 4% である。ただし直近 3 年に限ると C 大学が 25 件で 2 位になる、という場合がある。全期間だけ見ると見落とす変化で、期間を分けて見る意味はここにある。

分析ツールの使い方としては、オープンソースのデータ処理で出願人名を整理して集計する流れが、WIPO の特許分析ハンドブックなどの教材で扱われている [S1]。ただし同ハンドブックには出願人の集計・名寄せを独立して扱う章はなく、名寄せを機械学習で支援する余地がある程度の言及にとどまる [S1]。

## 読み方と限界

- 件数は価値ではない。大量に出願する企業が強いとは限らず、1 件で市場を押さえる特許もある（（未検証）一般的な注意）。
- 出願から公開まで約 18 か月かかるため、直近の件数は実際より少なく出る（未検証）。
- 子会社・合併・譲渡で出願人が変わるため、グループ単位に束ねるかを決めておく。
- 国によって出願の性格が違う（例: 日本は 1 件の請求項数が少なく件数が多くなりやすいと言われる（未検証））。国別に分けて比べるのが安全である。

## 関連

出願人の質や技術の構成まで見るには、ポートフォリオ分析（portfolio-analysis）に進む。名寄せの技法は applicant-name-normalization、数え方の誤りは family-double-counting と applicant-change を参照。
