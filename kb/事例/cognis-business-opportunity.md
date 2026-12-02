---
id: cognis-business-opportunity
title: Cognis の市場と特許の情報による事業機会の探索
title_en: Cognis - Patent Portfolio Analysis for Identifying R&D and Business Opportunities
type: 事例
stage: [母集団作成, 分析, 解釈]
purpose: [事業開発, 研究開発, 投資・提携]
level: 実務
tags: [競合分析, 価値評価, 提携, M&A, 出願動向, 欧州]
origin: Cognis Deutschland と WHU オットー・バイスハイム経営大学院（World Patent Information 2006）
related: [portfolio-analysis, grant-rate, family-size, forward-citations, partner-search, ma-due-diligence, count-is-not-value, country-filing-differences]
sources:
  - title: "Fabry, B., Ernst, H., Langholz, J., Köster, M. Patent portfolio analysis as a useful tool for identifying R&D and business opportunities - an empirical application in the nutrition and health industry. World Patent Information 28(3), 215-225 (2006)"
    url: https://doi.org/10.1016/j.wpi.2005.10.004
    accessed: 2026-12-02
  - title: OpenAlex 書誌レコード（著者ごとの所属）
    url: https://api.openalex.org/works/doi:10.1016/j.wpi.2005.10.004
    accessed: 2026-12-02
  - title: EconPapers（RePEc）の書誌と要旨
    url: https://econpapers.repec.org/RePEc:eee:worpat:v:28:y:2006:i:3:p:215-225
    accessed: 2026-12-02
  - title: NutraIngredients「End uses dominate supplement patent landscape」（2006-07-18）
    url: https://www.nutraingredients.com/Article/2006/07/18/End-uses-dominate-supplement-patent-landscape
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations: {}
---
# Cognis の市場と特許の情報による事業機会の探索

## 概要

ドイツの化学会社 Cognis の知財部門の担当者と、ドイツの経営大学院の研究者が、特許ポートフォリオ分析で研究開発と事業の機会を探す方法を、栄養補助食品（サプリメント）の市場に当てはめて示した論文である [S1][S3]。公開の特許データベースだけで、企業ごとの出願の活発さと特許の質を比べ、提携先や買収先の候補を見つけられることを示した [S3]。

## 誰が分析したか

論文の著者は 4 人で、記録された所属は 2 つに分かれる [S2]。

- Cognis Deutschland の知的資本の部門（Department of Intellectual Capital）: 第 1 著者の Bernd Fabry と Martin Köster
- WHU オットー・バイスハイム経営大学院のイノベーション・技術経営の部門: Holger Ernst と Jens Langholz

したがってこの事例は、**企業の知財部門と大学の研究者の共同の分析**であり、企業だけの分析でも、外部の研究者だけの分析でもない。業界紙の記事は、Köster を Cognis の調査の責任者、Fabry を同大学院で教える欧州特許弁理士として紹介している [S4]。どちらが分析のどの部分を担ったかは、本文を読めておらず確かめられていない（未検証）。なお Cognis は後に BASF の一部となった（未検証）。

## 背景

サプリメントは原料の供給会社と最終製品の会社が入り組む市場で、原料を売る側から見ると、どの会社が強い権利を持ち、どこに組む相手や買う相手がいるかが事業の判断に直結する。業界紙の記事によれば、著者らは特許情報を体系的に選んで評価することが事業機会の判断に役立つことを示すため、この市場を例に選んだ [S4]。

## 特許情報の使い方

要旨によれば、分析はコンピュータを使った特許ポートフォリオ分析で、データはすべて公開の特許データベースから取った [S3]。特許データから、企業の出願の活発さ、ポートフォリオの質、特許戦略の国際的な広がりと技術的な広がりを読み取り、企業どうしの相対的な革新力と特許の強さを、グラフとレーダーチャートで比べた [S3]。ポートフォリオの比べ方は portfolio-analysis に当たる。

業界紙の記事は、もう少し具体的な手順を伝えている [S4]。

- 1991〜2003 年の出願を対象にし、検索で約 10,500 件の文献を集めた。
- 量（出願の活発さ）と質を分けて評価した。質は、登録になった割合（grant-rate）、国際的な広がり（family-size に近い考え方）、技術の広がり、審査での被引用の頻度（forward-citations）を、時間で重み付けして組み合わせた。
- 特許の強さを「活発さ × 質」で計算した。

これらの手順の細部（重みの値、技術の広がりの測り方）は、本文で確かめられていない（未検証）。

## 結果

業界紙の記事が伝える結果は次のとおり [S4]。年間の出願は 1994 年に 500 件を下回っていたが、その後は年 20% 以上の伸びが続いた。10 件を超えて出願した会社は 100 社に満たず、市場はきわめて細かく分かれていた。強さの順位では Nestlé が 1 位で、Abbott Laboratories は件数が少ないのに質の高さで 2 位に上がった。上位 10 に 3 つのロシアの研究機関が入ったが、出願がロシアだけに限られるため質は低いと評価された。最終製品を売る会社の出願が多く、用途の特許が中心の市場だと読んだ [S4][S3]。

要旨は、知識の保護にとって特許がどれだけ大事かもこの市場について調べ、提携や買収の相手になりうる会社を特定したと述べている [S3]。Cognis が実際にこの結果をどの事業判断に使ったかは、どの資料にも書かれていない（未検証）。

## 学び

- 件数だけで順位を付けない。件数では下位でも質で上がる会社（この例の Abbott）があり、件数は価値ではない（count-is-not-value）という注意を、数字で示した早い例である。
- 出願国が 1 か国に限られる出願の多い会社は、件数の割に強さが小さい。国による出願の性格の違い（country-filing-differences）を、質の指標の一つとして扱っている。
- 原料の供給会社の目で「誰と組むか・誰を買うか」から問いを立てると、ポートフォリオ分析が提携先の探索（partner-search）や M&A の知財デューデリジェンス（ma-due-diligence）の入口になる。

## 注意

- 出版社のページは読めず、公開の書誌データ（OpenAlex・Semantic Scholar）にも要旨は無かった。要旨は RePEc の書誌ページで確かめ、具体的な数字は業界紙の記事に頼っている。数字は論文の本文で照合していない。
- 業界紙の記事は論文を紹介した二次資料で、記者の要約が入っている。
- 2006 年の論文で、データは 1991〜2003 年の出願である。現在の市場の順位を示すものではない。
