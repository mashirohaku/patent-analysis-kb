---
id: rag-opportunity-analysis
title: 技術×機能のマトリクスと根拠つき生成（RAG）による発明の検討の支援（研究段階）
title_en: Technology-Function-Guided Drafting with eTFM and RAG-based LLMs
type: 分析手法
stage: [分析, 報告・活用]
purpose: [研究開発, 知財実務]
level: 応用
tags: [生成AI, 研究開発, テキスト分析, 台湾]
origin: Kuo・Wu・Trappey・Hung（2026、World Patent Information 87）
related: [problem-solution-matrix, cross-field-opportunity-analysis, function-based-opportunity-discovery, llm-patent-analysis, whitespace-analysis, llm-hallucination, llm-patent-lifecycle-review-2026]
sources:
  - title: 'Kuo, C.-E., Wu, C.-Y., Trappey, A. J. C., Hung, L.-P. A technology-function-guided patent drafting framework incorporating eTFM and RAG-based large language models: Evidence from a sustainable energy storage case study. World Patent Information 87, 102515 (2026)'
    url: https://doi.org/10.1016/j.wpi.2026.102515
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  complements: [problem-solution-matrix, cross-field-opportunity-analysis]
  limited_by: [llm-hallucination]
method:
  questions:
    - 技術×機能のマトリクスのどの升を狙って発明の案を書くか
    - 生成した案が、狙った技術と機能の升に本当に収まっているか
  input:
    required: [対象分野の特許の母集団, 技術と機能の 2 軸で特許を並べたマトリクス]
    optional: [検索して根拠に渡す特許の本文]
  output:
    - 技術×機能のマトリクス（どの升が混み、どの升が空いているか）
    - 狙った升に対する、根拠の特許を添えた発明の案（下書き）
    - 案が狙った升に収まっているかの確かめの結果
  suitable_for:
    - 空いた升を手がかりに、研究者と知財の担当が発明の案を練る
    - 生成 AI の出力を、目的の技術と機能から外れないよう縛る
  unsuitable_for:
    - 生成した案の新規性・進歩性の判断
    - 実務でそのまま使える書類の作成（研究段階の手法である）
  quality_checks:
    - 根拠に渡した特許が実在し、案の記述がその特許の内容に沿っているかを読む
    - マトリクスの升への特許の振り分けを抜き取りで確かめる
    - 案が既存の特許と同じことを言っていないかを、別の検索で確かめる
  human_judgment:
    - 技術と機能の軸の決め方
    - どの升を狙うか
    - 案を研究開発や出願の検討に進めるかどうか
---
# 技術×機能のマトリクスと根拠つき生成（RAG）による発明の検討の支援（研究段階）

## 概要

特許を「技術」と「機能」の 2 軸で並べたマトリクスで狙う升を決め、検索で取り出した特許を根拠に大規模言語モデル（LLM: Large Language Model）に発明の案を書かせ、最後に同じマトリクスで案が狙った升に収まったかを確かめる枠組みである。台湾の Kuo・Wu・Trappey・Hung が 2026 年に World Patent Information に発表した [S1]。研究は台湾の国家科学及技術委員会の助成を受けている [S1]。論文の題は特許の文書の下書きを支える枠組みとしているが、このデータベースでは、機会の探索から発明の案づくりまでをつなぐ手法として載せる。要旨は出版社の版で読めず、要旨の紹介文で確かめた範囲で書く（以下、要旨による）。

## 使う場面

技術×機能のマトリクスで空いた升や薄い升が見えたとき、そこに入る発明を研究者と知財の担当が一緒に考える場面で使う。LLM に自由に書かせると、狙った技術や機能から外れた案や、根拠の無い案が出やすい。この枠組みは、マトリクスを「分析の道具」から「生成を縛る道具」に広げ、技術と機能の組を書く目標として与えることで、外れを抑えようとする [S1]。

## 進め方

1. 対象分野の特許を集め、計算機で技術と機能の 2 軸のマトリクスを作る。論文ではこれを eTFM と呼ぶ [S1]。作り方の細部は確かめていない（未検証）
2. マトリクスから狙う技術と機能の組（升）を決める [S1]
3. 狙った升に関係する特許を検索で取り出し、根拠として LLM に渡して案を書かせる（RAG: Retrieval-Augmented Generation、検索で取った文書を根拠に生成する方法）[S1]
4. 書けた案が狙った升に収まっているかを、同じマトリクスで確かめる [S1]
5. 人が案を読み、根拠の特許と照らして直す（このデータベースでの整理）

## 具体例

論文は、持続可能なエネルギーの貯蔵の分野で事例の検証をしている [S1]。使い方の例を挙げると、蓄電池の特許を「電極の材料・電解質・セルの構造」と「長寿命化・安全性・低コスト」の表に並べ、件数の少ない「電解質×安全性」の升を狙って、根拠の特許を添えた案を書かせ、案がその升に入るかを確かめる、という流れになる（架空の例）。論文の件数・評価の方法・結果の数値は確かめていない（未検証）。

## 読み方と限界

研究段階の手法であり、企業で使われた実績は確かめていない。マトリクスで升に収まったことは、案が狙いに沿っていることを示すだけで、新しいことや役に立つことを示さない。LLM は根拠を添えても内容を取り違えることがあるため、根拠の特許を人が読んで照らす。空いた升は、作れない・要らないから空いている場合もあるので、需要と実現性を別に確かめる。著者らは、発想の方法論（TRIZ）に基づく発想支援や、文書を丸ごと生成する方法との違いを打ち出している（要旨の紹介文による。未検証）。

## 関連

技術×機能のマトリクスは、日本の実務の課題×解決手段マトリクスと同じく 2 軸の表で特許を並べるもので、併せて読むと軸の取り方の違いが分かる。異分野の技術機会を LLM で解決案にまとめる手法とは、根拠の特許を渡して生成を縛る点が共通する。生成 AI の誤りの防ぎ方は、生成 AI の誤りの項目を参照。
