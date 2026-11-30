---
id: population-determines-conclusion
title: 母集団が結論を決める
title_en: The Search Population Determines the Conclusion
type: 考え方
stage: [母集団作成, 解釈]
purpose: [経営戦略, 事業開発, 研究開発, 知財実務]
level: 入門
tags: [母集団, キーワード, 特許分類, 品質管理]
origin: 特許分析の実務で共有される原則（WIPO ガイドラインの検索戦略の位置づけを踏まえる）
related: [recall-precision, noise-reduction, keyword-bias, search-strategy-documentation, macro-semi-micro, classification-keyword-combination]
sources:
  - title: WIPO, Guidelines for Preparing Patent Landscape Reports（公式の出版物ページ）
    url: https://www.wipo.int/publications/en/details.jsp?id=3938
    accessed: 2026-11-29
  - title: WIPO, Patent Analytics（公式サイト）
    url: https://www.wipo.int/en/web/patent-analytics
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# 母集団が結論を決める

## 要点

母集団とは、分析の対象として検索で集めた特許の集まりである。後段の図表や統計がどれほど丁寧でも、母集団に漏れや混入があれば結論はゆがむ。分析の質は、母集団の質を超えられない。

## なぜ大事か

WIPO は特許分析を「データを取得し、評価し、示す」流れとして説明しており [S2]、最初のデータ取得が後の全工程の土台になる。ここがずれると、出願人のランキングも、技術の伸びも、ホワイトスペース（出願の空白）の判断も、すべてずれた土台の上に立つ。しかも図表は整って見えるので、誤りに気づきにくい。

## 具体例

（架空の例）「全固体電池」の動向を調べる。

- 検索式を「全固体」というキーワードだけで作ると、固体電解質を「固体イオン伝導体」と書く出願が漏れる。分野の出願は実際より少なく見え、伸びを過小評価する。
- 逆に、電池全般の分類を広く取りすぎると、液系の電池の出願が大量に混じり、全固体電池の企業ランキングに関係の薄い企業が入る。
- 同じ分野でも、前者では「素材メーカーが少ない分野」、後者では「大手電機が圧倒的な分野」という、まったく違う結論になりうる。

## 実践のしかた

- 検索の前に、何を知りたいか（目的）と、どこまでを分野に含めるかの境目を文章で決める。
- 分類とキーワードを組み合わせて作り、片方だけに頼らない。
- 件数が増えすぎたり少なすぎたりしたら、数をそろえるのでなく、漏れとノイズ（関係のない特許）を抜き取りで調べる。
- 検索式、検索した日、データベース、対象の国と期間を記録し、同じ母集団を再現できるようにする。
- 結論を出す前に、母集団を少し変えた場合（式を広げる、分類を足す）にも結論が保たれるか確かめる。保たれなければ、その差を報告に書く。
- 母集団の範囲（ファミリー単位か出願単位かなど、数え方の単位）を先に決める。

## 関連

漏れとノイズの測り方は recall-precision と noise-reduction、偏りは keyword-bias、記録は search-strategy-documentation を参照。WIPO のガイドライン本文は取得できず、検索戦略に関する詳細な記述は確認できていない（未検証）。具体例は架空である。
