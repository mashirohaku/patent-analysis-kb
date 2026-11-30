---
id: llm-hallucination
title: 生成 AI の誤り：番号・出願人の捏造
title_en: LLM Hallucination in Patent Work
type: 落とし穴
stage: [前処理, 分析, 報告・活用]
purpose: [知財実務, 経営戦略, 研究開発]
level: 実務
tags: [生成AI, 品質管理, テキスト分析]
origin: Ji ほか（2022）、Dahl ほか（2024）
related: [llm-patent-analysis, applicant-name-normalization, search-strategy-documentation, text-mining, population-determines-conclusion]
sources:
  - title: Ji et al., Survey of Hallucination in Natural Language Generation (arXiv 2202.03629)
    url: https://arxiv.org/abs/2202.03629
    accessed: 2026-11-29
  - title: Dahl et al., Large Legal Fictions - Profiling Legal Hallucinations in Large Language Models (arXiv 2401.01301)
    url: https://arxiv.org/abs/2401.01301
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# 生成 AI の誤り：番号・出願人の捏造

## 何が起きるか

大規模言語モデル（LLM: Large Language Model）に特許の分析を頼むと、実在しない公開番号、実際とは違う出願人名、存在しない請求項の内容などを、もっともらしい文章で返すことがある。分析者が見落とすと、誤った番号や社名が報告書にそのまま載る。

## なぜ起きるか

生成モデルは意図しない内容を出力しやすく、これは自然言語生成の分野で幻覚（ハルシネーション）として整理されている [S1]。法律分野の研究では、判例について検証できる質問をしたところ、幻覚の発生率が約 58%（ChatGPT 4）から約 88%（Llama 2）に達したと報告されている [S2]。また、モデルは利用者の誤った前提を正せないことが多く、自分が幻覚を起こしているかを常に把握できるわけでもない [S2]。番号や社名のように 1 文字違えば別物になる情報は、特に誤りが致命的になる。特許番号に同じ誤りが起きる度合いは、この研究が扱った判例とは別なので、本項では具体的な率を示さない（未検証）。

## 具体例

（架空の例）「A 社の電池技術の主要特許を 5 件挙げて」と頼むと、書式は正しいが実在しない番号が混じる。誤った読み方は、その一覧をそのまま競合分析に使うこと。正しい読み方は、番号を特許データベースで検索し、存在・出願人・発明の内容が回答と合うかを 1 件ずつ確かめること。出願人名も、「A 社」の別表記や子会社を勝手に統合・分離していないかを元データと照らす。

## 防ぎ方

- 番号・出願人・日付・件数は、LLM に記憶から答えさせず、データベースから取った値を渡して整理させる
- LLM が出した番号は、必ずデータベースで実在と内容を確かめてから使う
- 要約や分類をさせるときは、元の文章を与え、元にない内容を足させない。判断の根拠となる箇所を示させる
- 一部を人が抜き取って検査し、誤り率を記録する
- 使ったモデル・指示文・実行日を記録する（再現性のため）

## 関連

生成 AI による特許の分類・要約（llm-patent-analysis）、出願人の名寄せ（applicant-name-normalization）、検索式の記録と再現性（search-strategy-documentation）、テキストマイニング（text-mining）。
