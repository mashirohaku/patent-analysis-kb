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
  - title: 'GenAI Innovation Soaring, With Patent Activity Nearly Tripling in Two Years（WIPO 報道発表 PR/2026/957、2026 年 7 月 14 日）'
    url: https://www.wipo.int/pressroom/en/articles/2026/article_0012.html
    accessed: 2026-12-01
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-12-01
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

限界は、直近の年が公開の遅れで少なく出ること、件数が特許の質や事業化を示さないこと、生成 AI の定義次第で母集団が大きく変わることである。

## 2026 年の更新（Technology SPARK）

WIPO は 2026 年 7 月 14 日、短い分析の報告の新しい形（Technology SPARK）で、この報告書の数字を 2025 年まで延ばした更新版を出した [S3]。

- 公開された生成 AI の特許ファミリーは、2023 年の約 1 万 4,000 件から 2025 年の 3 万 7,800 件超へ増えた。2024〜2025 年の 2 年間で 5 万 6,000 件を超え、2014〜2023 年の 10 年分の合計を上回った [S3]
- 人工知能に関わる特許ファミリーのうち生成 AI の割合は、2017 年の 4.2%、2023 年の 6.1% から 8.7% に上がった [S3]
- 2024〜2025 年の出願人の首位はソフトバンクで約 3,000 ファミリー。続いてテンセント、平安保険グループ、百度で、上位 10 者のうち 6 者が中国に拠点を置く [S3]
- 2023〜2025 年の年平均成長率は、中国 64%、米国 92%、日本 210% で、日本は発明者の所在国の順位で 4 位から 3 位に上がった。欧州ではドイツが英国を抜いた [S3]

2024 年版の上位 5 者（テンセント・平安・百度・中国科学院・IBM）に名前の無かったソフトバンクが首位になり、WIPO は、生成 AI の出願が技術の会社だけでなく金融・通信・基盤などの大企業にも広がったと説明している [S3]。手法の面では、同じ定義と数え方で年を延ばすことで推移を比べられるようにしている。ただし直近の年は公開の遅れで少なめに出るので、2025 年の数字は後で増える前提で読む。更新版の本文の母集団の手順（2024 年版から変えたか）は、本項目では確かめていない（未検証）。
