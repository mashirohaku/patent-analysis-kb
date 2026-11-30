---
id: filing-trend
title: 出願件数の推移分析
title_en: Patent Filing Trend Analysis
type: 分析手法
stage: [分析, 解釈]
purpose: [経営戦略, 研究開発, 政策]
level: 入門
tags: [出願動向, 統計, 可視化, 競合分析]
origin: 特許統計の基本手法。各国特許庁・EPO・特許庁の技術動向調査が標準的に採用
related: [patent-map, technology-life-cycle, growth-rate, publication-lag, family-double-counting, applicant-ranking, epo-iea-batteries-2020, epo-quantum-2023, jpo-ai-inventions-survey, jpo-tech-trend-surveys, uspto-inventing-ai-2020, wipo-ai-trends-2019, wipo-genai-landscape-2024, wipo-plr-collection]
sources:
  - title: MONOist 競合他社の戦略を読み解くパテントマップ（知財マネジメントの基礎知識 5）
    url: https://monoist.itmedia.co.jp/mn/spv/1006/04/news101_3.html
    accessed: 2026-11-29
  - title: EPO "Assessing the life cycle of technologies"
    url: https://www.epo.org/en/searching-for-patents/helpful-resources/patent-knowledge-news/assessing-life-cycle-technologies
    accessed: 2026-11-29
  - title: EPO "Why are patent statistics important?"
    url: https://www.epo.org/en/service-support/faq/searching-patents/patent-statistics/why-are-patent-statistics-important
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  precedes: [patent-map, technology-life-cycle]
  complements: [growth-rate]
  limited_by: [publication-lag, family-double-counting]
  demonstrated_by: [epo-iea-batteries-2020, epo-quantum-2023, jpo-ai-inventions-survey, jpo-tech-trend-surveys, uspto-inventing-ai-2020, wipo-ai-trends-2019, wipo-genai-landscape-2024, wipo-plr-collection]
method:
  questions: [分野の出願は伸びているか横ばいか減っているか, 業界は新しい技術分野にどれだけ力を入れ始めたか, 競合の出願は特定の年から増えたか止まったか]
  input:
    required: [母集団の文献ごとの年（優先日・出願日・公開日のいずれか）]
    optional: [出願人, 国, ファミリーの単位, 出願人数]
  output: [年次の件数グラフ, 変化点の説明文]
  suitable_for: [分野全体の勢いを最初に示す, 競合の出願の増減の把握, 他の分析の入口]
  unsuitable_for: [右端の落ち込みから衰退を言うこと, 件数から発明の価値を言うこと, 国内の件数だけで国の技術力を比べること]
  quality_checks: [直近 1〜2 年を公開の遅れの分だけ割り引いて読む, ファミリー単位で数えるかを決めたか, 母数が小さいときの伸び率を件数と併せて見る, 変化点の理由を出来事の記事で裏を取る]
  human_judgment: [集計する年の基準の選び方, 変化点の理由の解釈]
---
# 出願件数の推移分析

## 概要

ある技術分野・出願人・国の特許を、年ごとの件数で並べて増減を見る、最も基本的な分析です。伸びているのか、横ばいか、減っているのかが分かり、他の分析の入口になります。競合が出願を増やしているか減らしているかを把握できる、と解説されています [S1]。

## 使う場面

- 新しい技術分野に、業界がどれだけ力を入れ始めたかを見るとき
- 競合 A 社の出願が、特定の年から急に増えた（または止まった）かを確かめるとき
- 技術動向調査で、分野全体の勢いを最初に示すとき（特許庁の技術動向調査も出願件数の年次推移から入るのが一般的とされる。未検証）

## 進め方

1. 母集団を作る（分類とキーワードで）
2. 集計する年の基準を決める。優先日（最初の出願日）の年は、発明がなされた時期に近く、技術の動きを見るのに向く。出願日や公開日の年は、制度や公開のタイミングの影響を受ける（未検証）
3. 件数の数え方を決める。同じ発明を各国に出すと件数が増えるため、国際的なファミリー単位で数えると、発明の数に近づく [S2]
4. 年ごとの件数を折れ線または棒で描く。出願人や国で色分けすると、誰が伸ばしたかが分かる
5. 変化点（急に増えた年・減った年）を見つけ、その年の出来事（製品発表、規制、競合の参入など）を調べる
6. 直近の年を割り引いて読む（下記）

出力は、年次の件数グラフと、変化点の説明文です。

## 具体例

EPO の成熟度の分析では、洋上風力の国際的なファミリーを 2002〜2022 年で数え、出願人数と合わせて 4 つの時期に分けています [S2]。件数が増えている時期でも、出願人が減って個人発明者が抜ける「再編」の時期があると、件数だけでは分かりません。件数に出願人数を添えると、増減の理由が読みやすくなります。

（架空の例）電池分野で、A 社の件数が 2018 年に 20 件、2021 年に 80 件と 4 倍になっていれば、その間に重点分野に決めた可能性があります。事業の発表や投資の記事で裏を取ります。

## 読み方と限界

- 出願から公開まで約 18 か月かかるため、最近 1〜2 年は件数が少なく出ます。右端が落ちていても、衰退とは限りません（落とし穴: 出願から公開までの空白）。EPO の統計解説も、公開の遅れで直近が低く出ることに触れています [S3]（取得できた説明の信頼性に限りがあり、未検証）。
- 件数は発明の価値ではありません。小さな改良の大量出願で増えることもあります。
- 国や企業ごとに出願の習慣が違います。国内の出願件数だけで国の技術力を比べるのは危険です。
- 伸び率は母数が小さいと大きく振れます。件数と併せて見てください。

## 関連

図にまとめる方法はパテントマップ、段階の判定は技術ライフサイクル分析、数値で伸びを示すには出願の伸び率を使います。
