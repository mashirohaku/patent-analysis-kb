---
id: technology-mining-review
title: 技術マイニングの計量書誌的な総説
title_en: "Mapping the field: A bibliometric literature review on technology mining"
type: 文献
stage: [目的設定, 分析]
purpose: [研究開発, 事業開発, 経営戦略]
level: 実務
tags: [テキスト分析, 引用, 新規事業, 研究開発, 中国]
origin: Xinyue Hu・Huiming Gu・Yongli Tang・Bo Wang（Heliyon 10 巻 1 号、2024 年。電子版 2023 年 12 月）
related: [patent-analysis-review-2013, patent-research-academic-overview, topic-modeling, sao-analysis, morphology-analysis, gtm-technology-opportunity, technology-roadmap, citation-analysis]
sources:
  - title: "Hu, Gu, Tang, Wang. Mapping the field: A bibliometric literature review on technology mining. Heliyon 10(1) e23458 (2024)（DOI のページ）"
    url: https://doi.org/10.1016/j.heliyon.2023.e23458
    accessed: 2026-12-02
  - title: Europe PMC の書誌レコード（PMCID PMC10767374、要旨・キーワード・ライセンス）
    url: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC10767374&resultType=core&format=json
    accessed: 2026-12-02
  - title: PMC オープンアクセスの本文（BioC 形式、PMC10767374）
    url: https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC10767374/unicode
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations: {}
---
# 技術マイニングの計量書誌的な総説

## 書誌

中国・広州の暨南大学管理学院の Xinyue Hu、Huiming Gu、Yongli Tang、Bo Wang による総説で、学際的な学術誌 Heliyon の 10 巻 1 号（2024 年、論文番号 e23458）に載った。電子版の公開は 2023 年 12 月 14 日、DOI は 10.1016/j.heliyon.2023.e23458、ライセンスはクリエイティブ・コモンズ表示（CC BY）で、本文は PubMed Central（PMC）でも無料で読める [S1][S2]。

## 何を示したか

技術マイニング（TM: Tech Mining）は、テキストマイニングなどの道具で科学・技術・技術革新の情報を分析し、技術の監視や意思決定に役立つ知見を作る方法を指す。最初に定義したのは Alan Porter とされる [S3]。この総説は、技術マイニングの研究の土台と最前線を、論文の引用関係から整理した [S2]。

材料は、学術論文の索引 Web of Science の自然科学・社会科学の索引から集めた 2006〜2023 年の論文で、選別後の 277 件である（2023 年は途中まで）。掲載の多い誌は Technological Forecasting and Social Change（65 件）、Scientometrics（45 件）、IEEE Transactions on Engineering Management（27 件）だった [S3]。方法は、同じ文献を一緒に引かれる関係（共引用分析）で研究の土台を、同じ文献を引く関係（書誌結合）で研究の最前線を描き、内容を読んで解釈し、成長率・新しさ・学術上の影響・まとまりの 4 つの性質で新しく伸びるテーマを見分けた。地図の作成には VOSviewer を使った [S3]。

研究の土台は 4 つに分かれた。新興技術のテキスト分析、計量書誌学、特許分析、戦略的な技術管理である。特許分析の群には、特許の引用分析、主語・動作・目的語（SAO）の意味分析、発明の問題解決理論（TRIZ）などが入り、4 つの中で最も歴史が長い [S3]。最前線は 5 つのクラスタで、技術トピックの分析（87 件）、技術ロードマップ（63 件）、技術の構成要素の分析（60 件）、技術機会の分析（35 件）、技術管理と意思決定の支援（32 件）である [S3]。このうち技術トピックの分析、技術機会の分析、技術管理と意思決定の支援が新しく伸びるテーマで、技術ロードマップと構成要素の分析は成熟したテーマと判断された [S2][S3]。

## 特許情報分析での使い道

第一に、技術機会を探す手法の系譜を知る入口になる。最前線の技術機会の分析には形態分析（morphology-analysis）のような手法が入り、構成要素の分析には SAO の分析（sao-analysis）が入る [S3]。生成位相マッピングによる技術機会の探索（gtm-technology-opportunity）も同じ流れにある。たとえば研究開発部門から「自社技術の新しい組み合わせ先を探したい」と頼まれたとき、この総説の技術機会のクラスタから読む論文を選べる。

第二に、技術トピックの分析で中心になるトピックモデル（topic-modeling）が最も伸びているテーマだと分かる [S3]。第三に、技術ロードマップ（technology-roadmap）の作成に特許・論文を使う研究が成熟していることは、ロードマップづくりで手法を選ぶときの安心材料になる。

## 限界・その後

著者自身が、Web of Science だけを使ったため漏れがありうること、引用が 8 回以上の文献に絞ったため最近の論文を見落としうること、引用に基づく方法は論文の関係を強く見せすぎることがあると断っている [S3]。2023 年初めまでのデータなので、生成 AI による技術マイニングは入っていない。特許研究の全体を引用ネットワークで描いた俯瞰（patent-research-academic-overview）や、より古い特許分析の総説（patent-analysis-review-2013）と並べて読むと、技術マイニングが特許分析の中でどこに位置するかが分かる。
