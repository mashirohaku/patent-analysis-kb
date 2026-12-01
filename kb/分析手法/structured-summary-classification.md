---
id: structured-summary-classification
title: '構造化した要約を介した生成 AI の細かい分類'
title_en: 'Granular Classification via Structured Semantic Summaries'
type: 分析手法
stage: [前処理, 分析]
purpose: [経営戦略, 研究開発, 事業開発]
level: 応用
tags: [生成AI, 機械学習, テキスト分析, 競合分析]
origin: 'Giuntelli・Spreafico・Precorvi・Russo（2026、World Patent Information 85 巻 102454）'
related: [llm-patent-analysis, custom-classification, classification-accuracy-check, problem-solution-matrix, whitespace-analysis, llm-hallucination]
sources:
  - title: 'Patent intelligence in the age of AI: Unlocking strategic insights through granular classification（Giuntelli ほか, World Patent Information, 2026, 102454）'
    url: https://doi.org/10.1016/j.wpi.2026.102454
    accessed: 2026-12-01
  - title: 'OpenAlex の書誌レコード（W7147405109、要旨・著者・掲載日）'
    url: https://openalex.org/W7147405109
    accessed: 2026-12-01
  - title: 'Large language models in the patent lifecycle: A systematic review（Jiang ほか, World Patent Information, 2026, 102506）'
    url: https://doi.org/10.1016/j.wpi.2026.102506
    accessed: 2026-12-01
verification: 一部未検証
status: 現行
next_review: 2027-03-01
updated: 2026-12-01
relations:
  complements: [custom-classification, classification-accuracy-check]
  precedes: [problem-solution-matrix, whitespace-analysis]
  limited_by: [llm-hallucination]
method:
  questions: [キーワードでは拾いにくい細かい技術区分に、各件をどう振り分けるか, 技術×用途の表のどの升目に誰が出願しているか]
  input:
    required: [母集団の請求項・要約・明細書, 人が決めた分類の軸と定義]
    optional: [比較する企業の一覧, 公的な研究資金の採択データなど特許以外の資料]
  output: [件ごとの構造化した要約, 多次元の分類の結果, 技術×用途の表, 升目ごとのクラスタと時間の流れ]
  suitable_for: [言い方が揺れやすい細かい区分の分類, 競合数社の技術の位置取りの比較, 空白の升目の探索]
  unsuitable_for: [根拠の原文を確かめずに結論に使うこと, 権利範囲の判断]
  quality_checks: [キーワード検索との再現率・適合率の比較, 要約と分類の根拠が原文にあるかの照合, 抜き取りでの人の判断との一致]
  human_judgment: [分類の軸と粒度, 要約に入れる項目の設計, 升目の読み取りと示唆]
---
# 構造化した要約を介した生成 AI の細かい分類

## 概要

特許の全文を大規模言語モデル（LLM: Large Language Model）にそのまま読ませるのではなく、まず各件を決まった項目の「構造化した要約」に書き直し、その要約を使ってクラスタリングと多次元の分類を行う手法である [S1][S2]。要約と分類は、母集団の原文を検索して根拠にしながら作らせる（RAG: Retrieval-Augmented Generation、検索拡張生成）ことで、作り話を抑えて根拠をたどれるようにする [S2]。

## 使う場面

- 同じ技術が会社ごとに違う言葉で書かれ、キーワードでは区分を拾いきれないとき
- 技術×用途の表を細かい升目で作り、競合の位置取りや空白の升目を見たいとき
- 升目の中をさらに分けて、時間の流れや伸びの速さを比べたいとき

## 進め方

1. 分類の軸と定義を人が決める（独自分類の設計と付与、custom-classification と同じ）。
2. 要約の項目を決める。例: 解決したい課題・技術の手段・用途・効果（項目の例はこのデータベースでの整理）。
3. 各件を LLM で構造化した要約に書き直す。原文の該当箇所を検索して渡し、根拠の段落を残させる [S2]。
4. 要約をもとに、クラスタリングと多次元の分類を行う [S2]。
5. キーワード検索の結果と比べ、再現率と適合率を確かめる。抜き取りで人の判断との一致も見る（classification-accuracy-check）。
6. 技術×用途の表を作り、升目ごとにクラスタ・時間の流れ・出願人別の件数を見る [S2]。

出力は、件ごとの要約と分類、技術×用途の表、升目ごとの深掘りの材料である。

## 具体例

Giuntelli ほか（2026）は、ロボット分野で Siemens・東芝・三菱の 3 社の特許を対象に、この枠組みを大きな規模で試した [S2]。脚で歩くロボットの区分のように言い方が揺れやすい分類では、キーワード検索より再現率も適合率も良かったと報告している [S2]。さらに技術×用途の表から、競合の位置取り、空白の升目、分野をまたぐ技術の動きを読み、欧州の公的な研究資金の採択データと突き合わせて、企業の出願の流れと公的な研究投資の重点のずれも示した [S2]。

（架空の例）医療用の接着剤の母集団 1,500 件を、「接着の仕組み」×「使う臓器」の表に振り分けるとき、各件を 4 項目の要約にしてから分類し、キーワードだけの分類と 100 件で比べて、取りこぼしの少ない方を採る。

## 読み方と限界

- 要約の項目の設計が結果を決める。項目が粗いと細かい分類はできず、項目に無い観点は後から拾えない。
- 根拠の照合を入れても、要約の言い換えで意味がずれることはある。升目の結論に使う件は原文で読む。
- 論文の報告は 1 つの分野・3 社での試行で、改善の幅の具体的な数字は本項では確かめていない（未検証）。他の分野や日本語の公報で同じ効果が出るかは分からない。
- LLM の研究全体でも、特許に合った評価の指標はまだ足りないと指摘されている [S3]。人の判断との一致を確かめる手順は省かない。

## 関連

生成 AI による特許の分類・要約（llm-patent-analysis）の発展形で、全文を直接分類する代わりに要約の段を挟む点が違う。分類の結果は課題×解決手段マトリクス（problem-solution-matrix）やホワイトスペース分析（whitespace-analysis）の材料になる。作り話の型は llm-hallucination を参照。
