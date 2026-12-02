---
id: patent-research-academic-overview
title: 学術文献における特許研究の俯瞰
title_en: "Patent research in academic literature. Landscape and trends with a focus on patent analytics"
type: 文献
stage: [目的設定, 分析]
purpose: [研究開発, 知財実務, 政策]
level: 実務
tags: [引用, テキスト分析, 機械学習, 統計, 国際]
origin: Cristian Mejia・梶川裕矢（Frontiers in Research Metrics and Analytics、2024 年の巻、2025 年 1 月公開）
related: [technology-mining-review, patent-analysis-review-2013, citation-analysis, main-path-analysis, technology-convergence, whitespace-analysis, text-mining, llm-patent-lifecycle-review-2026]
sources:
  - title: "Mejia, Kajikawa. Patent research in academic literature. Landscape and trends with a focus on patent analytics. Frontiers in Research Metrics and Analytics 9 (2024)（DOI: 10.3389/frma.2024.1484685 の本文ページ）"
    url: https://www.frontiersin.org/journals/research-metrics-and-analytics/articles/10.3389/frma.2024.1484685/full
    accessed: 2026-12-02
  - title: Europe PMC の書誌レコード（PMCID PMC11751822、要旨・キーワード・ライセンス）
    url: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC11751822&resultType=core&format=json
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations: {}
---
# 学術文献における特許研究の俯瞰

## 書誌

東京大学未来ビジョン研究センターの Cristian Mejia と梶川裕矢による論文で、計量書誌学の学術誌 Frontiers in Research Metrics and Analytics の 9 巻（2024 年）に載り、2025 年 1 月 8 日に電子版が公開された。DOI は 10.3389/frma.2024.1484685、ライセンスはクリエイティブ・コモンズ表示（CC BY）で、本文は無料で読める [S1][S2]。

## 何を示したか

特許を扱う学術研究の全体像を、論文どうしの引用のつながりから描いた [S1]。学術論文の索引データベース Web of Science の中核の収録範囲で、主題に「patent」を含む論文を期間を限らず集めると、2024 年 5 月末の時点で 103,738 件あった。引用のつながりを持つ 50,070 件でネットワークを作り、医学で血管の「開存」を意味する patent を扱う群を人手で除いて、知的財産としての特許を扱う 27,119 件を分析した [S1]。まとまりの抽出にはネットワークのクラスタリングの手法（Louvain 法）を使い、15 のクラスタと 93 の小クラスタを得た [S1]。

大きいクラスタは、特許分析と技術革新の動き（3,660 件）、特許制度と生物医学の技術革新（3,455 件）、特許分析と技術予測の高度な手法（3,183 件）、特許政策の経済的な影響（2,659 件）などである [S1]。研究の柱は、特許制度の基礎、指標の開発、方法の進歩、知財管理の実務、さまざまな応用の 5 つが互いにつながる形で、特許戦略・技術への影響・特許引用の研究が中心にあると要約している [S2]。

本データベースにとって大事なのは、方法を扱う第 3 クラスタの中身である。小クラスタとして、技術の動向と技術革新の評価、テキストマイニングと機械学習、データ駆動の方法、特許引用のネットワークと発展の経路、自然言語処理（NLP）による空白領域の発見、技術融合の分析、特許情報を使った製品設計と知識移転が並ぶ [S1]。新しく伸びているテーマとして、環境・持続可能性、企業の技術革新と金融、分野をまたいだ AI と機械学習の利用を挙げる [S1][S2]。

## 特許情報分析での使い道

第一に、手法の研究がどの系統に分かれているかを知る地図になる。第 3 クラスタの小クラスタは、このデータベースの引用分析（citation-analysis）、主経路分析（main-path-analysis）、技術融合の分析（technology-convergence）、ホワイトスペース分析（whitespace-analysis）、テキストマイニング（text-mining）にほぼ対応する。たとえば技術融合の新しい手法を探すとき、この小クラスタの論文から読み始めれば、関連研究の中心に早くたどり着ける。

第二に、論文の集め方そのものが、特許分析の母集団作りの見本になる。広い語で集め、引用のつながりで絞り、意味の違う「patent」を人手で除き、クラスタに名前を付ける手順は、特許の母集団で同音異義の語を除くノイズ除去と同じ考え方である。

## 限界・その後

Web of Science の収録と英語の題名・要旨に依り、引用のつながりを持たない論文は除かれるため、新しく引用の少ない研究は漏れやすい。クラスタの名付けや医学の群の除外は人手の判断に依る [S1]。2024 年 5 月までのデータなので、それ以降の生成 AI の研究の伸びは、大規模言語モデルの総説（llm-patent-lifecycle-review-2026）などで補う。より古い時点の総説（patent-analysis-review-2013）や、技術マイニングに絞った総説（technology-mining-review）と並べると、研究の重心の移り方が見える。
