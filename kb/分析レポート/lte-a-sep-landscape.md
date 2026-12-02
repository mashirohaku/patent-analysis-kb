---
id: lte-a-sep-landscape
title: LTE-Advanced の標準必須特許の分析
title_en: "Essential patent portfolios to monitor technology standardization strategies: Case of LTE-A technologies"
type: 分析レポート
stage: [分析, 解釈]
purpose: [経営戦略, 知財実務, 投資・提携]
level: 実務
tags: [標準, 競合分析, 価値評価, 可視化, 引用, 韓国]
origin: Kujhin Jeong・Heeyong Noh・Youngkeun Song・Sungjoo Lee（亜洲大学校・韓国電子通信研究院）（2017）
related: [sep-analysis, portfolio-analysis, hhi, forward-citations, competitor-benchmarking, qualcomm-sep-licensing, patent-map]
sources:
  - title: "Jeong, Noh, Song, Lee (2017) Essential patent portfolios to monitor technology standardization strategies: Case of LTE-A technologies. Journal of Engineering and Technology Management 45, 18-36"
    url: https://doi.org/10.1016/j.jengtecman.2017.07.001
    accessed: 2026-12-02
  - title: OpenAlex の書誌レコード（著者の所属・巻号・キーワード）
    url: https://api.openalex.org/works/W2745144989
    accessed: 2026-12-02
  - title: Semantic Scholar の書誌レコード（要約文 TLDR）
    url: https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.jengtecman.2017.07.001?fields=title,abstract,year,authors,venue,tldr
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations: {}
---
# LTE-Advanced の標準必須特許の分析

## 基本情報

韓国の研究者 4 人が、移動通信の規格 LTE-Advanced（LTE-A: 第 4 世代の移動通信の高度化版）にかかわる標準必須特許（SEP: Standard Essential Patent）を企業ごとに分析した論文である [S1]。著者は亜洲大学校（Ajou University）産業工学科の Kujhin Jeong・Heeyong Noh・Sungjoo Lee と、韓国電子通信研究院（ETRI）の Youngkeun Song [S2]。2017 年に Journal of Engineering and Technology Management の第 45 巻（18〜36 ページ）に載った英語の論文で、出版社のページは購読制である [S1][S2]。この項目は、出版社のページが開けなかったため、書誌データベースの記録と要約文だけをもとに書いている。全文と要旨の本文は読めていない。

## 問い

規格づくりでは、自社の技術を規格に入れて必須特許を多く持つことが、ライセンス収入と交渉力に直結する。論文の問いは、「各社が必須特許をどう積み上げているかを、特許のポートフォリオの形から読み取り、規格化の戦略として見張れないか」である [S1][S3]。たとえば、同じ件数の必須特許を持つ 2 社でも、特定の技術項目に集中しているのか、広く浅く持っているのかで、戦略は違って見える（架空の例）。

## 母集団と手法

論文は、必須特許の戦略を分析するための「ポートフォリオの地図」を 5 種類つくり、それを LTE-A の事例に当てはめた [S3]。書誌データベースのキーワードには、必須特許・ポートフォリオ分析・特許の集中度・特許の質が並んでいる [S2]。検索で見た目録の要旨の断片によれば、5 つの地図は「集中」「活動」「多様性」「質（画期性）」「質（影響）」の観点である（未検証）。必須特許の母集団は、標準化団体への必須宣言（たとえば欧州電気通信標準化機構（ETSI）の宣言のデータベース）から取ったと思われるが、要旨を読めておらず確かめていない（未検証）。各地図の具体的な指標（集中度の算出式、画期性や影響の測り方としての被引用数など）も未確認である（未検証）。

## 主な結果

- 5 種類のポートフォリオの地図を提案し、通信の LTE-A 技術で事例分析をした [S3]。
- 対象は必須特許を多く持つ主要 10 社で、そのうち上位 3 社がそれぞれ違う特徴の戦略をとっていたとされる（目録の要旨の断片による、未検証）。
- 2026 年 12 月時点で、OpenAlex 上の被引用は 15 件である [S2]。
- 社名ごとの件数・順位は確かめていない（未検証）。

## 手法として学べること

まねできる点は、必須特許を「何件持っているか」だけで比べず、集中・広がり・質という複数の軸の地図に分けて読む構成である。標準必須特許の分析（sep-analysis）では件数の多寡が話題になりやすいが、件数が近い会社どうしでも戦略の違いが見えるようにする工夫として参考になる。集中度にハーフィンダール・ハーシュマン指数（HHI）、質に被引用数を当てるのが自然な組み立てである（このデータベースでの整理）。

限界もある。必須宣言は会社の自己申告で、実際に規格に必須かどうかは別に判断が要る。また、10 年近く前の 4G の分析なので、5G 以降の規格では対象の会社と構図が変わっている。自分の分析に使うときは、論文本体で母集団の取り方と指標の定義を確かめてから使う必要がある。
