---
id: llm-patent-analysis
title: '生成 AI による特許の分類・要約'
title_en: 'LLM-based Patent Classification and Summarization'
type: 分析手法
stage: [前処理, 分析]
purpose: [知財実務, 研究開発, 事業開発]
level: 応用
tags: [生成AI, 機械学習, テキスト分析]
origin: '特許向け自然言語処理の概説は Jiang・Goetz（2024）。ベンチマークは IPBench（2025）'
related: [llm-hallucination, embedding-clustering, problem-solution-matrix, text-mining, quantitative-qualitative]
sources:
  - title: 'Natural Language Processing in the Patent Domain: A Survey（Jiang, Goetz, 2024、Artificial Intelligence Review 58 掲載）'
    url: https://arxiv.org/abs/2403.04105
    accessed: 2026-11-29
  - title: 'IPBench（Wang ら, 2025）'
    url: https://arxiv.org/abs/2504.15524
    accessed: 2026-11-29
  - title: 'Large language models in the patent lifecycle: A systematic review（Jiang ほか, World Patent Information, 2026, 102506）'
    url: https://doi.org/10.1016/j.wpi.2026.102506
    accessed: 2026-12-01
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-12-01
relations:
  complements: [embedding-clustering]
  limited_by: [llm-hallucination]
method:
  questions: [母集団の各件はどの独自の分類（課題・解決手段・用途）に入るか, 数千件の要約を同じ観点で書き揃えられるか, 請求項の構成要件はどう分けられるか]
  input:
    required: [請求項と要約, 人が作った分類の定義（含める例・含めない例つき）]
    optional: [必要な段落に絞った明細書, 少数の件の人手の正解]
  output: [件ごとの分類・根拠・確信度, 人の判断との一致率の記録, 同じ観点で揃えた要約]
  suitable_for: [独自の分類の付与, 数千件の要約の書き揃え, 構成要件の分解の下ごしらえ]
  unsuitable_for: [全件の結果を無検証で信じること, 番号・出願人・年などの事実を出させること]
  quality_checks: [少数の件で人の判断との一致を確かめる, 無作為に抽出した件を人が再確認する, 根拠の語句が原文にあるかを照合する, 実行日とモデル名・版を記録したか]
  human_judgment: [分類の定義と粒度, 重要な件の原文での確認]
---
# 生成 AI による特許の分類・要約

## 概要

大規模言語モデル（LLM: Large Language Model）に特許文書を読ませ、技術分類の付与、課題と解決手段の抽出、要約を行わせる手法である。人手では数週間かかる数千件の読み込みを短縮できる反面、誤りが混じるため、検証の手順とセットで使う。特許を対象とした自然言語処理は、分析系 9 種と生成系 4 種の課題に整理されている [S1]。

## 使う場面

- 母集団の各件に、独自の分類（課題・解決手段・用途）を付けるとき
- 数千件の要約を、同じ観点で短く書き揃えるとき
- 請求項の構成要件を箇条書きに分解する下ごしらえ

## 進め方

1. 分類の定義を先に人が作る。各分類に定義文と、含める例・含めない例を付ける。
2. 入力を決める。請求項と要約を渡し、長い明細書は必要な段落に絞る。
3. 指示文を作る。出力形式（例: 分類名と根拠の語句を JSON で返す）を固定し、「定義にないときは該当なしと答える」と明記する。
4. 少数の件（例: 50 件）で試し、人の判断との一致を確かめて指示文を直す。
5. 全件に適用し、無作為に抽出した件を人が再確認する。件数が大きい分類ほど、確認の割合を上げる。
6. 根拠の語句が原文にあるかを機械的に照合する。

出力は、件ごとの分類・根拠・確信度と、一致率の記録である。

## 具体例

IPBench は、知的財産分野の知識を測る 8 制度・20 課題のベンチマークで、17 の LLM を評価した。最も良かったモデルでも正答率は 75.8% にとどまり、知財・法律に特化したオープンなモデルは汎用の商用モデルより低かったと報告されている [S2]。つまり、そのままでは 4 件に 1 件近くを誤る可能性があり、全件を無検証で信じる使い方は危うい。

（架空の例）電池特許 2,000 件に「課題」の分類を付けるとき、50 件の人手の正解と比べて一致率 85% を確認し、一致しなかった型を指示文に反映して再実行する。

## 読み方と限界

- 同じ指示でも出力が揺れる。温度設定を下げ、実行日とモデル名・版を記録する。
- 要約は、元にない内容を足したり、技術用語を言い換えて意味を変えたりすることがある。重要な件は原文に当たる。
- 番号・出願人・年のような事実は、LLM に思い出させず、データベースの値を使う。2018〜2026 年初めの査読付き研究 129 件を整理した体系的レビューでも、作り話への対策として、確かな資料を検索して根拠にしながら文章を作る仕組み（RAG: Retrieval-Augmented Generation、検索拡張生成）が主流になったとされ、LLM は人が見張る補助の道具として使うのが良いと結論している [S3]。
- 分類の一致率は分類の粒度に左右される。細かい分類ほど一致率は下がる。
- 特許の分類や要約に LLM を使う各方式の精度比較は、研究ごとに条件が異なる。個別の数値は本項で未確認（未検証）。

## 関連

誤りの類型は llm-hallucination で扱う。意味の近さで機械的にまとめる embedding-clustering は、LLM の分類の下書きや検算に使える。
