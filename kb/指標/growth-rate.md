---
id: growth-rate
title: 出願の伸び率（前年比と年平均成長率）
title_en: Growth Rate of Patent Filings (YoY and CAGR)
type: 指標
stage: [分析, 解釈]
purpose: [経営戦略, 研究開発, 事業開発, 政策]
level: 入門
tags: [出願動向, 統計, 新規事業, 研究開発]
origin: 一般的な成長率の計算（特許統計では WIPO などが年次で公表）
related: [filing-trend, technology-life-cycle, publication-lag, patents-as-leading-indicator, rta, whitespace-analysis, epo-4ir-2020, epo-iea-batteries-2020, epo-plastics-2021, jpo-annual-report, wipo-ai-trends-2019, wipo-world-ip-indicators]
sources:
  - title: Wikipedia, Compound annual growth rate
    url: https://en.wikipedia.org/wiki/Compound_annual_growth_rate
    accessed: 2026-11-29
  - title: WIPO, IP Statistics（World Intellectual Property Indicators）
    url: https://www.wipo.int/en/web/ip-statistics
    accessed: 2026-11-29
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-29
relations:
  complements: [filing-trend, technology-life-cycle]
  limited_by: [publication-lag]
  demonstrated_by: [epo-4ir-2020, epo-iea-batteries-2020, epo-plastics-2021, jpo-annual-report, wipo-ai-trends-2019, wipo-world-ip-indicators]
method:
  questions: [この分野・出願人の出願はどれだけの速さで増減しているか, 件数は少なくても勢いのある技術はどれか, 分野の伸びは全体の伸びより速いか]
  input:
    required: [年ごとの出願件数（出願日か優先日で数える）]
    optional: [ファミリーの情報（同じ出願の重複を除く）, 比べる基準になる全体の出願件数]
  output: [前年比, 期間を明記した年平均成長率（CAGR）, 分野の CAGR と全体の CAGR の差]
  suitable_for: [立ち上がっている技術の候補を見つける, 成熟や縮小の兆候をつかむ]
  unsuitable_for: [直近 1〜2 年の伸びの判断, 事業の拡大の断定, 件数が少ない分野の勢いの断定]
  quality_checks: [始点と終点の年を明記する, 件数と一緒に報告する, 折れ線グラフで途中の山と谷を見る, 分類の改訂や制度の変更が無いか確かめる]
  human_judgment: [始点と終点の年の選び方, 母集団と数える日付の決め方]
---
# 出願の伸び率

## 定義

出願件数の伸び率は、ある技術分野・出願人・国の出願が、どれだけの速さで増減しているかを示す。よく使う形は 2 つある。

- 前年比：（当年の件数 − 前年の件数）÷ 前年の件数
- 年平均成長率（CAGR: Compound Annual Growth Rate）：（終点の件数 ÷ 始点の件数）^（1 ÷ 年数）− 1 [S1]

CAGR は、始点から終点までを毎年同じ率で増えたと仮定したときの率で、途中の年の凸凹をならして 1 つの数字にする [S1]。

## 何が分かるか

件数の多さではなく、勢いが分かる。件数が少なくても伸び率が高い分野は、新しく立ち上がっている技術の候補である。件数が多いのに伸び率が頭打ちか負なら、成熟または縮小の兆候として読める（技術ライフサイクルの段階判断と組み合わせる）。

使い方の例（架空の例）：技術 X の出願が 2019 年に 100 件、2024 年に 200 件なら、5 年間の CAGR は 2^(1/5) − 1 ≈ 14.9% である。技術 Y が 2019 年に 1,000 件、2024 年に 1,200 件なら CAGR は約 3.7% で、件数は Y が多いが、勢いは X が上と分かる。

WIPO は世界の特許出願などの統計を毎年公表しており、最新版（2026 年版、2025 年の統計）が公開されている。国別・分野別の伸び率の比較に使える [S2]（伸び率の数値そのものは取得したページに無く、ここでは書かない）。

## 計算のしかた

1. 母集団（分野・出願人）と、数える日付を決める。通常は出願日か優先日。公開日では公開の遅れが混ざる
2. 年ごとの件数を数える（同じ出願の重複を除くため、ファミリー単位が望ましい）
3. 前年比と、複数年の CAGR を両方出す。CAGR は始点と終点の年の選び方で変わるので、期間を明記する

## 注意点

- 直近 1〜2 年は、出願から公開までの遅れで件数が少なく出て、伸び率が負に見える。この期間を含めた伸び率は信頼できない（[publication-lag](publication-lag.md)）
- 始点の件数が小さいと、少しの増加でも伸び率が大きくなる。件数と一緒に報告し、件数が少ないときは伸び率の解釈を控える
- CAGR は始点と終点だけを使い、途中の山や谷を隠す [S1]。折れ線グラフで推移も見る
- 分類の改訂や出願制度の変更で、分野の件数が急に変わることがある
- 出願の増加は、事業の拡大を意味するとは限らない。件数は価値ではない（[count-is-not-value](count-is-not-value.md)）
- 全体の出願が伸びている中では、分野の伸びが全体より速いかを比べる（分野の CAGR と全体の CAGR の差を見る）

## 関連

推移のグラフは [filing-trend](filing-trend.md)、段階の判断は [technology-life-cycle](technology-life-cycle.md)、偏りは [rta](rta.md)、先行指標としての扱いは [patents-as-leading-indicator](patents-as-leading-indicator.md)。
