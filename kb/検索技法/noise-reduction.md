---
id: noise-reduction
title: ノイズ除去と母集団の精査
title_en: Noise Reduction and Population Refinement
type: 検索技法
stage: [母集団作成, 前処理]
purpose: [知財実務, 経営戦略, 研究開発]
level: 実務
tags: [母集団, 品質管理, キーワード, 特許分類]
origin: 検索実務で広く使われる作業（特定の提唱者はいない）
related: [recall-precision, keyword-design, classification-keyword-combination, applicant-name-normalization, keyword-bias, jpo-tech-trend-surveys]
sources:
  - title: Wikipedia "Precision and recall"
    url: https://en.wikipedia.org/wiki/Precision_and_recall
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  complements: [recall-precision, applicant-name-normalization]
  limited_by: [keyword-bias]
  demonstrated_by: [jpo-tech-trend-surveys]
method:
  questions: [母集団にどれだけノイズが混ざっているか, ノイズは何が原因で混ざったか, 除外条件が当たりの文献まで削っていないか]
  input:
    required: [検索で集めた母集団の題名・要約・請求項]
    optional: [見本にする既知の当たり文献, ノイズの多い分類の情報]
  output: [ノイズの割合とノイズに共通する語・分類, 除外語や分類の限定を加えた検索式, 除いた条件と前後の件数の記録]
  suitable_for: [件数や出願人ランキングがノイズで歪むのを防ぐ, 多すぎて全件を読めない検索結果の整理, 多義語を含む検索式の結果の精査]
  unsuitable_for: [件数の多いテーマでのノイズの割合の確定, 再現率を下げずに適合率だけを上げること]
  quality_checks: [既知の当たり文献が除外のあとも残っているか確かめる, 無作為に抜いた 50〜100 件でノイズの割合を見る, 除外語の選び方が偏っていないか確かめる]
  human_judgment: [当たりとノイズの判定, 除外条件の付け方, 検索式で除けないものを除くルール]
---
# ノイズ除去と母集団の精査

## 概要

検索で集めた文献には、目的と関係のない文献（ノイズ）が混ざります。ノイズを取り除き、母集団を目的に合う形に整える作業が、ノイズ除去と精査です。適合率（拾った文献のうち当たりの割合）を上げる作業にあたります [S1]。

## 使う場面

- 動向分析で、件数や出願人ランキングがノイズで歪むのを防ぐとき
- 検索結果が多すぎて、全件を読めないとき
- 同じ語が別の意味で使われる語（多義語）を含む検索式を使ったとき

## 進め方

1. 母集団から無作為に 50〜100 件を抜き、題名・要約・請求項の一部を読んで、当たりとノイズに分ける。出力は、ノイズの割合と、ノイズに共通する語・分類。
2. ノイズの原因を分類する。語の多義（別分野で同じ語が出る）、分類の広さ、出願人の取り違えが典型。
3. 検索式側で除く。除外語（NOT 条件）、分類による限定、キーワードを要約・請求項に限る、などを使う。
4. 除外条件が当たりも削っていないかを確かめる。既知の当たり文献が残っているかで確認する（再現率の確認）。
5. 検索式で除けないものは人手またはルールで除く。件数が多ければ、ノイズ判定の簡単なルールや機械学習による仕分けを使う場合もある（手法の効果は案件による）（未検証）。
6. 除いた条件と件数を記録する。母集団の前後の件数、除外理由を残せば、後から再現できる。

## 具体例

（架空の例）「ハイブリッド」で自動車の動力を検索したところ、ハイブリッド（混成）集積回路や、ハイブリッド型の別の製品が混ざった。ノイズの多い分類を調べて、動力関連の分類との掛け合わせで絞り、さらに、集積回路の語を除外語に加える。絞り込み後も、見本としていた重要文献 20 件がすべて残ることを確かめてから採用する。

## 読み方と限界

- 絞るほど適合率は上がりますが、再現率は下がりやすい（両者は一般にトレードオフ）[S1]。除外条件は、広げたときの損失を意識して付けます。
- 件数が少ないテーマでは、精査を人手で全件行える一方、多い場合は抽出調査で割合を推定するにとどまります。
- 除外語の選び方が偏ると、母集団そのものが偏ります（keyword-bias を参照）。

## 関連

再現率と適合率の測り方は recall-precision。語の設計は keyword-design、分類との掛け合わせは classification-keyword-combination。出願人の取り違えは applicant-name-normalization、語の偏りは keyword-bias。
