---
id: knowledge-network-opportunity-discovery
title: 知識ネットワークを作り、評価して技術機会を探す
title_en: Technology Opportunity Discovery by Constructing, Evaluating and Searching Knowledge Networks
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 事業開発]
level: 応用
tags: [テキスト分析, 機械学習, 研究開発, 新規事業, 中国]
origin: Ren と Zhao（2020、Technovation）が提案
related: [sao-analysis, text-mining, gtm-technology-opportunity, function-based-opportunity-discovery, morphology-analysis, technology-convergence, rd-theme-selection]
sources:
  - title: Ren, H. & Zhao, Y. (2020) Technology opportunity discovery based on constructing, evaluating, and searching knowledge networks. Technovation 101, 102196
    url: https://doi.org/10.1016/j.technovation.2020.102196
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  alternative_to: [gtm-technology-opportunity, morphology-analysis]
  complements: [sao-analysis]
method:
  questions: [対象分野の技術の語は、どうつながり合っているか, まだ無いつながりのうち、価値の高い技術の組み合わせはどれか, 過去の特許で価値を左右した要因は何か]
  input:
    required: [対象分野の特許の本文, 技術の語どうしの文法の関係を取り出す解析, 価値を回帰で調べるための過去の特許]
    optional: [機会の候補を絞る専門家の知見]
  output: [分野の知識ネットワーク（技術の語を点、文法の関係を線にした網）, 機会の価値を点数にする目的の関数, 目的の関数で選んだ機会の候補（つながった部分の網）]
  suitable_for: [技術の要素の組み合わせとして機会を具体的に示したいとき, 価値の基準を過去のデータから決めたいとき]
  unsuitable_for: [候補が実現できることや需要があることの証明, 過去に評価されなかった種類の新しさの評価]
  quality_checks: [語の関係の抽出を抜き取りで確かめる, 探索の設定を変えても候補が安定するか]
  human_judgment: [対象分野の範囲, 価値を何で測るか（回帰の目的の変数）, 候補の網を技術の案として読み解くこと]
---
# 知識ネットワークを作り、評価して技術機会を探す

## 概要

特許の本文から技術の語どうしのつながりを取り出して分野の知識ネットワークを作り、その中の「つながった部分の網」を技術機会の単位として、価値の高いものを探し出す手法である。Ren と Zhao が、網を作る・評価する・探すの 3 段で組み立てた [S1]。技術機会を 1 つの語や 1 つの空白ではなく、語の組み合わせとして示すので、何を作ればよいかが具体的になる。

## 使う場面

Ren と Zhao は、それまでの技術機会の探索の研究に 3 つの弱点があるとした。機会の中身が具体的でない、機会の定め方のせいで価値のある候補がこぼれる、評価の基準に実証の裏付けが無い、の 3 点である [S1]。この手法は、次のようなときに向く。

- 研究開発のテーマを、技術の要素の組み合わせとして具体的に挙げたいとき
- 機会の良し悪しを、分析者の勘ではなく過去のデータで決めたいとき

## 進め方

要旨による。点と線の細かい定義、回帰の変数、探索の設定は要旨に無く、確かめていない。

1. 対象分野の特許を集め、本文の技術の語どうしの文法の関係（どの語がどの語に係るか）を解析して、分野の知識ネットワークを自動で作る [S1]
2. 技術機会を、知識ネットワークの中のつながった部分の網として表す [S1]
3. 過去の特許で回帰分析を行い、機会の価値に効く変数を選んで、候補の網を点数にする目的の関数を作る [S1]
4. 蟻の群れの動きをまねた最適化（アントコロニー最適化）で、目的の関数の値が高い機会の組を探す [S1]
5. 出てきた網を専門家が読み、技術の案として解釈する

## 具体例

Ren と Zhao は、機械の振動や音波を電磁的な方法で測る技術にこの方法を当てはめ、実行でき効果があったと報告した [S1]。

（架空の例）電池の特許から「電極」「被膜」「温度」「検出」などの語を点に、文法の関係を線にした網を作る。過去の特許で、被引用の多さに効く変数（たとえば網の広さや新しい語の割合）を回帰で選び、それで点数を付けて探すと、「被膜」「温度」「検出」がつながる小さな網が上位に出る。これを「被膜の状態から温度の異常を検出する」技術の案として読み、需要と実現性を確かめる。

## 読み方と限界

- 価値の基準は過去の特許から学ぶので、過去に評価されなかった種類の新しさは低く出るおそれがある（未検証）
- 語の関係の抽出は、文の書き方と解析器の精度に左右される。SAO の抽出（sao-analysis）と同じく、抜き取りで確かめる
- 最適化の探索は設定で結果が変わりうる。設定を変えて候補が安定するかを見る
- 出てきた網は技術の案であって、実現できることや需要があることの証拠ではない
- 要旨のみを読んだため、精度や評価の数値は確かめていない（未検証）

## 関連

SAO の三つ組で機能を取り出す方法は sao-analysis、特許の地図の空白から機会を探す方法は gtm-technology-opportunity、技術の構成要素の組み合わせ表で探す方法は morphology-analysis を参照。機能の似かよりで用途を探す方法は function-based-opportunity-discovery にある。
