---
id: llm-patent-lifecycle-review-2026
title: 'Jiang ほか 2026 特許の一生を通じた大規模言語モデルの体系的レビュー'
title_en: 'Large language models in the patent lifecycle: A systematic review'
type: 文献
stage: [母集団作成, 分析, 報告・活用]
purpose: [知財実務, 研究開発, 経営戦略]
level: 応用
tags: [生成AI, 機械学習, テキスト分析, 品質管理]
origin: 'Jiang・Arena・Sorce・Atherton（2026、World Patent Information 87 巻 102506）'
related: [llm-patent-analysis, llm-hallucination, semantic-search, text-mining, quantitative-qualitative]
sources:
  - title: 'Large language models in the patent lifecycle: A systematic review（Jiang ほか, World Patent Information, 2026, 102506）'
    url: https://doi.org/10.1016/j.wpi.2026.102506
    accessed: 2026-12-01
  - title: 'OpenAlex の書誌レコード（W7214490834、要旨・著者・掲載日）'
    url: https://openalex.org/W7214490834
    accessed: 2026-12-01
verification: 確認済み
status: 現行
next_review: 2027-12-01
updated: 2026-12-01
relations: {}
---
# Jiang ほか 2026 特許の一生を通じた大規模言語モデルの体系的レビュー

## 書誌

Pingfei Jiang・Andrea Pietro Arena・Salvatore Sorce・Mark Atherton による体系的レビューで、特許情報の専門誌 World Patent Information に 2026 年 9 月に掲載された（論文番号 102506、DOI 10.1016/j.wpi.2026.102506）[S1][S2]。誰でも読める公開の論文で、CC BY のライセンスである [S2]。

## 何を示したか

大規模言語モデル（LLM: Large Language Model）と生成 AI を特許の分析に使う研究は、分野をまたいで散らばっており、全体をまとめたものが無かった。著者らは、体系的レビューの報告の手順（PRISMA 2020）に沿って、2 つの学術データベース（Scopus・Web of Science）から 2018 年から 2026 年初めまでの査読付きの研究 129 件を選び出し、特許の一生の 3 つの段階に分けて整理した [S2]。

| 段階 | 研究の件数 |
|---|---|
| 創作と出願の前 | 36 件 |
| 審査と権利化 | 34 件 |
| 登録後の管理 | 60 件 |

主な所見は 4 つある [S2]。

1. 研究は 2024 年以降に急に増え、1 つの課題を試す探索的な研究から、複数の部品を組み合わせた実用の仕組みへと移っている
2. 誤り（もっともらしい作り話）の危険への対策として、外部の確かな資料を検索して根拠にしながら文章を作る仕組み（RAG: Retrieval-Augmented Generation、検索拡張生成）が主流になった
3. 特許に特有の評価の指標、図面と文章をまたいだ推論、AI が作った特許の文章を管理する決まりは、まだ足りない
4. LLM は人が見張ることを前提にした補助の道具として使うのが良く、人の代わりに自律して動かす段階にはない

## 特許情報分析での使い道

- 生成 AI による特許の分類・要約（llm-patent-analysis）を設計するときの全体の地図になる。自分の業務が 3 段階のどこにあるかで、参照すべき先行研究を探しやすい
- 番号や出願人を作り出してしまう誤り（llm-hallucination）への手当てとして、データベースの原文を検索して根拠にさせる設計を選ぶ根拠になる
- 特許に合った評価の指標が足りないという指摘は、AI の結果を人の判断との一致で確かめる手順を省けないことを意味する

（架空の例）競合 3 社の特許 3,000 件を課題で分類するとき、LLM に記憶で答えさせず、件ごとに請求項と要約を検索して渡し、出力に根拠の段落番号を付けさせる。人は 100 件を抜き取って一致を確かめる。

## 限界・その後

対象は Scopus と Web of Science に載った査読付きの研究に限られ、arXiv などの査読前の論文や、企業の内部の取り組みは入っていない。2026 年初めまでの研究が対象のため、その後に増えた AI エージェントによる検索の評価（例: 2026 年 10 月の PatEx-Gym や PatentAgentBench）は含まない。
