---
id: wipo-genai-landscape-2024
title: WIPO 生成 AI の特許ランドスケープ 2024
title_en: WIPO Patent Landscape Report - Generative Artificial Intelligence (GenAI)
type: 分析レポート
stage: [分析, 解釈]
purpose: [政策, 経営戦略, 研究開発]
level: 入門
tags: [出願動向, 生成AI, 競合分析, 国際出願, 政策]
origin: 世界知的所有権機関（WIPO、2024 年 7 月）
related: [wipo-ai-trends-2019, filing-trend, applicant-ranking, llm-patent-analysis, combining-nonpatent-info]
sources:
  - title: Patent Landscape Report - Generative Artificial Intelligence (GenAI) 主要な発見
    url: https://www.wipo.int/web-publications/patent-landscape-report-generative-artificial-intelligence-genai/en/key-findings-and-insights.html
    accessed: 2026-11-29
  - title: Patent Landscape Report - Generative Artificial Intelligence (GenAI) 目次ページ
    url: https://www.wipo.int/web-publications/patent-landscape-report-generative-artificial-intelligence-genai/en/index.html
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# WIPO 生成 AI の特許ランドスケープ 2024

## 基本情報

世界知的所有権機関（WIPO）が 2024 年に公開した、生成 AI（GenAI）の特許と科学論文のランドスケープ報告書である [S2]。特許は 2014〜2023 年に公開された特許ファミリー（同じ発明の複数国の出願をまとめた単位）を数え、論文は 2010 年以降を扱う [S1]。ウェブ上の電子版で、章ごとに読める [S2]。公開は 2024 年 7 月とされる（未検証）。

## 問い

生成 AI の特許はいつ、どの国で、誰によって、どの種類（画像、文章、音声など）で増えたのか。特許の動きは学術論文の動きとどう対応するのか [S1]。

## 母集団と手法

目次には、特許の特定と定義への対応づけ、文章の埋め込みモデル（Sentence BERT）、検索用のプロンプト、特許分類、データ収集と件数の数え方が付録として並ぶ [S1]。つまり、分類コードやキーワードだけでなく、言語モデルを使って候補を絞る手順を組み込んでいる。細部の手順は本文を読んでいないため確認できていない（未検証）。参考になるのは、新しい技術で既存の分類が追いつかないとき、機械学習で母集団を作る発想である。

## 主な結果

- 生成 AI の特許ファミリーは 2014 年の 733 件から 2023 年の 1 万 4,000 件超へ増えた。2017 年に変換器（トランスフォーマー）が登場して以降は 800%超の増加 [S1]。
- 科学論文は 2014 年の 116 件から 2023 年の 3 万 4,000 件超へ。論文の 45%超が 2023 年に集中する [S1]。
- 出願人の上位は、テンセント、平安保険グループ、百度、中国科学院、IBM の順である [S1]。
- 発明者の所在国では中国が 3 万 8,000 ファミリー超で、米国は約 6,300 である。上位の国で世界の生成 AI 特許の 94%を占める [S1]。
- 件数が多いのは画像・動画の分野（敵対的生成ネットワークで重要）で、文章と音声は大規模言語モデルで重要になる [S1]。

## 手法として学べること

ファミリー単位で数えると、国をまたぐ重複を避けられる。国別は出願先でなく発明者の所在で見ており、技術の出どころを読む設計として使える。特許と論文を並べ、論文が先に立ち上がる時間差を読む点は、2019 年の人工知能の調査（wipo-ai-trends-2019）と同じ型である。

限界は、直近の年が公開の遅れで少なく出ること、件数が特許の質や事業化を示さないこと、生成 AI の定義次第で母集団が大きく変わることである。続報として 2026 年の更新版があるが、本項目では確認していない（未検証）。
