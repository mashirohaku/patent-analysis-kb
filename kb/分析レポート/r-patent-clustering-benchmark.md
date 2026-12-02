---
id: r-patent-clustering-benchmark
title: R によるクラスタ・ベンチマーク・共同研究先の探索
title_en: "Patent data analytics for technology benchmarking: R-based implementation"
type: 分析レポート
stage: [分析, 解釈, 報告・活用]
purpose: [経営戦略, 研究開発, 投資・提携]
level: 実務
tags: [競合分析, 提携, 機械学習, 研究開発, 経営判断, 国際]
origin: Ragini Jain・Mukul Tripathi・Vivek Agarwal・Jaya Murthy（2020、World Patent Information）
related: [competitor-benchmarking, partner-search, domain-specific-patent-analytics, wipo-open-source-patent-analytics, embedding-clustering, portfolio-analysis, partner-search-workflow]
sources:
  - title: Jain, R., Tripathi, M., Agarwal, V., Murthy, J. (2020) Patent data analytics for technology benchmarking - R-based implementation. World Patent Information, 60, 101952（DOI のページ）
    url: https://doi.org/10.1016/j.wpi.2020.101952
    accessed: 2026-12-02
  - title: 同論文の書誌・著者の所属・キーワード（OpenAlex）
    url: https://api.openalex.org/works/doi:10.1016/j.wpi.2020.101952
    accessed: 2026-12-02
  - title: 同論文の書誌と要旨（Semantic Scholar）
    url: https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.wpi.2020.101952?fields=title,abstract,year,authors,venue,tldr
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations: {}
---
# R によるクラスタ・ベンチマーク・共同研究先の探索

## 基本情報

World Patent Information 誌の第 60 巻（論文番号 101952）に 2020 年に載った英語の学術論文である [S1][S2]。著者は Ragini Jain・Mukul Tripathi・Vivek Agarwal・Jaya Murthy の 4 人で、4 人とも所属は企業の Eaton Corporation の研究所にある知的財産センター（インド・プネ）である [S2]。つまり、大学の研究者ではなく、企業の知財部門の担当者がまとめた論文である。統計処理の言語 R で手順を実装した点を題名に掲げている。本文は無料では読めず、以下は要旨とキーワードによる [S2][S3]。

## 問い

ある技術分野の特許の全体像を、意思決定をする事業側の人にも分かり、具体的な行動につながる形で示せないか。著者らは、特許の統計だけでなく、自社がどの技術を重く見ているか（技術の優先順位）を分析に組み込めば、競争での強みの見極め、共同研究や提携の相手の候補探し、技術と製品の対応づけ、事業計画の判断に使える結果が出せる、と考えた [S3]。

## 母集団と手法

要旨によれば、入力は 2 つある。1 つは対象分野の特許の統計、もう 1 つは自社の技術の優先順位である [S3]。特許データにクラスタリング（似た文献を自動でまとまりに分ける手法）をかけ、そのとき自社の優先順位を考慮に入れる、というのが中心の手順である [S3]。キーワードには、技術のベンチマーク、特許ランドスケープの分析、クラスタリングのアルゴリズム、技術の協力、R での実装が挙がっている [S2]。

使ったクラスタリングの具体的なアルゴリズム、R のパッケージ、対象の技術分野・期間・件数は、要旨に書かれていない（未検証）。検索エンジンの要約では、ある 1 社のポートフォリオに当てはめ、別の 1 社にも同じ優先順位を使って同様の分析をしたとされるが、原文では確かめていない（未検証）。

## 主な結果

- 特許の統計と自社の技術の優先順位を組み合わせ、優先順位を考慮しながら特許データをクラスタリングする手順を示した [S3]。
- 結果の使い道として、競争での強みの見極め、共同研究・提携の候補の特定、技術と製品の対応づけ、事業判断と戦略計画を挙げている [S3]。
- 手順を、無料で使える統計処理の言語 R で実装している [S1][S2]。
- 具体的にどの会社が強い・どの相手が候補になった、といった数値や名前は、要旨では確かめていない（未検証）。

## 手法として学べること

まねできる点は 2 つある。第 1 に、クラスタリングの結果をそのまま見せず、自社の技術の優先順位で重みを付けてから比べる点である。たとえば（架空の例）、電力変換の特許を 10 のまとまりに分け、自社が重視する「高効率化」と「小型化」のまとまりだけを大きく見せれば、事業側は「どの領域で誰に負けているか」「どの領域に強い相手と組めるか」を一目で読める。分析の軸を企業の関心に合わせて設計するという考え方は、目的から逆算する分析と同じである。第 2 に、手順を R のコードにしておくことで、毎年同じ方法で更新でき、担当者が替わっても再現できる点である。

限界もある。クラスタの数や似かよりの測り方で、まとまりの切れ目は変わる。優先順位の重みも社内の判断なので、重みを変えると結論がどう動くかを確かめておく必要がある。また、特許の数で他社と比べるときは、件数が価値と一致しない点、出願の国による性格の違いに注意したい。企業の担当者が自社の方法として書いた論文なので、どの程度うまくいったかの独立した検証は無い。
