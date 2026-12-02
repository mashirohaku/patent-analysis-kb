---
id: patent-analysis-review-2013
title: 特許分析の研究の総説（World Patent Information 2013）
title_en: A literature review on the state-of-the-art in patent analysis
type: 文献
stage: [分析]
purpose: [知財実務, 研究開発]
level: 実務
tags: [テキスト分析, 可視化, 機械学習, 米国]
origin: Assad Abbas・Limin Zhang・Samee U. Khan（World Patent Information、2013 年 12 月の DOI 付与、2014 年 37 巻に掲載）
related: [text-mining, patent-map, embedding-clustering, topic-modeling, technology-mining-review, patent-research-academic-overview, llm-patent-lifecycle-review-2026]
sources:
  - title: "Abbas, Zhang, Khan. A literature review on the state-of-the-art in patent analysis. World Patent Information 37 (2014) 3-13（DOI のページ）"
    url: https://doi.org/10.1016/j.wpi.2013.12.006
    accessed: 2026-12-02
  - title: OpenAlex の書誌レコード（著者・所属・巻号・被引用数）
    url: https://api.openalex.org/works/doi:10.1016/j.wpi.2013.12.006
    accessed: 2026-12-02
  - title: Semantic Scholar の書誌レコード（自動要約 TLDR）
    url: https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.wpi.2013.12.006?fields=title,abstract,year,authors,venue,tldr
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations: {}
---
# 特許分析の研究の総説（World Patent Information 2013）

## 書誌

Assad Abbas、Limin Zhang、Samee U. Khan の 3 人（いずれも米国ノースダコタ州立大学）による総説で、特許情報の専門誌 World Patent Information の 37 巻（2014 年）3〜13 ページに載った。DOI の識別番号は 2013 年 12 月の番号で、オンライン公開は 2014 年 1 月である [S1][S2]。出版社のページは購読制で、要旨も公開の書誌データベースには載っていない [S2][S3]。この項目は、書誌データベースの情報と自動要約による。OpenAlex の集計では被引用は 620 件で、特許分析の総説としてよく引かれる [S2]。

## 何を示したか

計算機で特許を分析する研究をまとめた。特許文書の量が増え、人手で読むだけでは追いつかないことが出発点とされる（未検証）。中心は、特許分析の技法を分類した体系（タクソノミー）の提案と、今後の研究の方向の提示である [S3]。

体系は、大きくテキストマイニングに基づく技法と、可視化に基づく技法の 2 つに分けて整理していると広く紹介される（未検証）。前者には、文書の分類やクラスタリング、要約、主語・動作・目的語（SAO）の構造の抽出などの自然言語処理が入り、後者には、特許どうしの関係を描くネットワークや地図（パテントマップ）が入る、という整理である（未検証）。

## 特許情報分析での使い道

第一に、2013 年までの「計算機による特許分析」の地図として使える。たとえば社内で特許の自動分類を試すとき、まず従来どんな手法の系統があったか（語の頻度による分類、クラスタリング、ネットワーク図など）を、この総説の体系で押さえてから、新しい手法を選ぶ。テキストマイニング（text-mining）、パテントマップ（patent-map）、文書の埋め込みとクラスタリング（embedding-clustering）、トピックモデル（topic-modeling）の項目は、この体系のどこかに位置づけられる。

第二に、研究の時代の区切りとして使える。この総説の後、技術マイニングの計量書誌的な総説（technology-mining-review）や、学術文献の特許研究の俯瞰（patent-research-academic-overview）、大規模言語モデルの総説（llm-patent-lifecycle-review-2026）が出ている。これらと並べると、テキストの扱いが語の頻度から埋め込み、さらに生成 AI へと移ってきた流れが見える。

## 限界・その後

2013 年時点の総説なので、深層学習による文書の埋め込みや生成 AI は入っていない。後の総説は、この論文を初期の自動特許分析の総説の一つとして引いたうえで、深層学習以降を別に整理している（未検証）。また本文は購読制で、この項目では書誌と自動要約しか確かめていない。体系の細かな区分や、取り上げた個別の研究を引くときは、本文に当たってから使う。
