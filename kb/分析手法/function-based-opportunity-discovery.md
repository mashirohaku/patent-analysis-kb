---
id: function-based-opportunity-discovery
title: '機能の似かよりから技術の新しい用途を探す'
title_en: 'Function-based Technology Opportunity Discovery'
type: 分析手法
stage: [分析, 解釈]
purpose: [事業開発, 研究開発]
level: 応用
tags: [テキスト分析, 新規事業, 研究開発, 韓国]
origin: 'Yoon ほか（2015）が、特許から作った機能の知識ベースと 4 つの経路の探索の論理を組み合わせた枠組みとして提案'
related: [sao-analysis, use-discovery, use-discovery-workflow, product-landscape-analysis, cross-field-opportunity-analysis, gtm-technology-opportunity, patent-ontology, combining-nonpatent-info]
sources:
  - title: 'Yoon, J., Park, H., Seo, W., Lee, J.-M., Coh, B. & Kim, J. (2015) Technology opportunity discovery (TOD) from existing technologies and products: A function-based TOD framework. Technological Forecasting and Social Change 100, 153-167'
    url: https://doi.org/10.1016/j.techfore.2015.04.012
    accessed: 2026-12-02
  - title: 'Liu, Z., Feng, J. & Uden, L. (2023) From technology opportunities to ideas generation via cross-cutting patent analysis: Application of generative topographic mapping and link prediction. Technological Forecasting and Social Change 192, 122565'
    url: https://doi.org/10.1016/j.techfore.2023.122565
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  alternative_to: [product-landscape-analysis, cross-field-opportunity-analysis]
method:
  questions: [自社の既存の技術は、どの製品に使えるか, 自社の既存の製品は、どの技術で良くできるか, 既存の技術・製品を少し変えるならどの方向か]
  input:
    required: [多くの分野の特許から取り出した、技術・製品とその機能の知識ベース, 出発点にする自社の既存の技術または製品]
    optional: [需要・規制など特許以外の情報（候補の絞り込み）]
  output: [出発点と機能の似た技術・製品の候補の一覧, 4 つの経路（技術→変えた技術、技術→使える製品、製品→変えた製品、製品→良くする技術）ごとの機会の候補]
  suitable_for: [限られた資源で既存の技術の用途を広げたいとき, 自社の製品の弱点を補う技術を他分野から探すとき, 用途探索の初めの候補出し]
  unsuitable_for: [候補が性能・費用・規制の条件を満たし事業になるかの判断, 特許に出ない分野（営業秘密など）の候補探し]
  quality_checks: [機能の言い表し方の粒度を変えると候補がどう変わるか, 候補の実現性と需要を特許以外の情報で確かめる]
  human_judgment: [出発点の技術・製品と、その機能の言い表し方, 候補の実現性と需要の判断, どの経路の候補を追うか]
---
# 機能の似かよりから技術の新しい用途を探す

## 概要

技術や製品を「何をするものか」という機能で表し、機能の似た技術・製品を結んで、自社の技術の新しい使い道や、自社の製品を良くする技術を探す手法である。Yoon ほかは、多くの技術分野の 223,603 件の特許から、製品・技術・機能を構造化した知識ベースを作り、機能の意味の近さで機会を引き出す論理と組み合わせた [S1]。分野の名前や分類が違っても、機能が同じなら結べるところが要点である。

## 使う場面

- 研究開発の資源が限られ、新しい技術を一から足すより、手持ちの技術と製品から機会を探したいとき [S1]
- 技術シーズの用途探索で、分類や語では思いつけない遠い分野の候補を出したいとき
- 自社の製品の課題を、他分野で同じ機能を果たしている技術で解けないか探すとき

## 進め方

要旨による。知識ベースの作り方と類似度の測り方の細部は要旨に無く、確かめていない。

1. 多くの分野の特許から、技術・製品とその機能を取り出して知識ベースにする [S1]。機能を「動作＋目的語」で表す SAO の抽出（sao-analysis）がこの種の知識ベースの作り方の一つだが、Yoon ほかが同じ方法を使ったかは要旨では確かめられない（未検証）
2. 出発点にする自社の既存の技術または製品を決める
3. 機能の意味の近さで、出発点と結べる技術・製品を引き出す [S1]
4. 4 つの経路で機会を整理する。既存の技術→変えた技術、既存の技術→それを使える製品、既存の製品→変えた製品、既存の製品→それを良くする技術 [S1]
5. 候補を専門家が読み、実現性と需要を特許以外の情報で確かめる

## 具体例

Yoon ほかは試作のシステムを作り、いくつかの既存の技術・製品を出発点に機会を引き出してみせた。要旨には対象の名前は書かれていない [S1]。

（架空の例）「微細な泡を作って汚れを浮かせる」洗浄の技術を出発点にすると、機能の近い「液体に気体を細かく混ぜる」を持つ製品として、水耕栽培の酸素の供給や、飲料の口当たりの調整が候補に出る。前者は「技術→使える製品」の経路、後者は機能の言い換えが要る遠い候補で、需要と規制を別に確かめる。

似た考え方は他の手法にもある。Liu ほかは、特許分類で対象の技術と参照する技術の関係を見つけ、類似度とリンク予測で参照の側の発想を対象の側へ移した [S2]。

## 読み方と限界

- 機能が似ていても、性能・費用・規制の条件が合うとは限らない。候補は仮説で、事業になるかは別に調べる
- 知識ベースに入っている特許の範囲で探すので、特許に出ない分野（営業秘密・ソフトウェアの運用など）は候補に出にくい
- 機能の言い表し方の粒度で結果が変わる。「加熱する」と「乾燥させる」を同じとみるかは人が決める
- 要旨のみを読んだため、精度や評価の数値は確かめていない（未検証）

## 関連

機能の取り出しは sao-analysis、特許と製品の情報を語の埋め込みで結ぶ方法は product-landscape-analysis、機能の階層化と生成 AI で異分野を探す方法は cross-field-opportunity-analysis を参照。用途探索の全体の流れは use-discovery と use-discovery-workflow にある。
