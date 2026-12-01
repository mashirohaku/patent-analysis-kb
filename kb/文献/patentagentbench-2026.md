---
id: patentagentbench-2026
title: 'PatentAgentBench 2026 特許実務 8 種での AI エージェントの評価'
title_en: 'PatentAgentBench: Benchmarking LLM Agents with Professional Patent Task Suites'
type: 文献
stage: [母集団作成, 分析, 解釈]
purpose: [知財実務, 事業開発]
level: 応用
tags: [生成AI, 機械学習, 権利情報]
origin: 'Hu ほか（2026、arXiv 2610.35031）'
related: [prior-art-search, fto-search, invalidity-search, claim-analysis, llm-patent-analysis, llm-hallucination]
sources:
  - title: 'PatentAgentBench: Benchmarking LLM Agents with Professional Patent Task Suites（Hu ほか, arXiv 2610.35031, 2026）'
    url: https://arxiv.org/abs/2610.35031
    accessed: 2026-12-01
verification: 確認済み
status: 現行
next_review: 2027-12-01
updated: 2026-12-01
relations: {}
---
# PatentAgentBench 2026 特許実務 8 種での AI エージェントの評価

## 書誌

Yijie Hu ほか 9 名の論文で、2026 年 10 月 26 日に arXiv に投稿され、11 月 16 日に第 2 版に改訂された（arXiv 2610.35031）[S1]。査読付きの掲載は本項の取得日の時点では確かめていない。

## 何を示したか

大規模言語モデル（LLM: Large Language Model）と、検索や文書の閲覧を自分で繰り返す AI エージェントが、特許の実務を確かにこなせるのか、という問いを立てている。既存の評価基準は扱う業務の種類が少なく、参考資料や候補の文献を先に渡してしまうため、証拠を集める段階を簡単にしすぎている、というのが問題意識である [S1]。

PatentAgentBench は、実際の特許の記録と専門家の資料から作った 510 の課題を、8 つの業務に分けている [S1]。

| 業務の種類 | 中身 |
|---|---|
| 検索型 | 新規性の調査、侵害予防調査（FTO: Freedom to Operate）、意匠の侵害予防調査、無効資料調査 |
| 読み比べ型 | クレームチャート（請求項の構成要件と証拠の対応表）の作成 |
| 作成型 | 明細書の作成、拒絶理由通知への応答、特許の翻訳 |

検索型の課題では候補の集合を渡さず、AI が特許の集まりを自分で探して比べる必要がある [S1]。評価は、業務ごとの指標と、専門家が確かめた正解と採点の基準を組み合わせている [S1]。

7 つの LLM を 4 種類のエージェントの実行環境で動かした結果、今の仕組みは、新規性を見極めること、リスクを評価すること、実務家の意図をくむことに、業務の流れ全体を通して苦労していると報告している [S1]。

## 特許情報分析での使い道

- 先行技術調査（prior-art-search）・侵害予防調査（fto-search）・無効資料調査（invalidity-search）を AI エージェントに任せる範囲を決めるときの根拠になる。候補を渡さずに探させると、見落としが起きやすい前提で、人の検索と突き合わせる
- クレーム分析（claim-analysis）でのクレームチャート作成は、構成要件と証拠の対応づけが評価の中心である。AI の下書きは、対応づけた段落を人が原文で確かめる
- 生成 AI による特許の分析（llm-patent-analysis）の確かめ方を、業務の種類ごとに分けて設計する、という考え方の裏付けになる

（架空の例）新製品の侵害予防調査で、AI エージェントに候補特許を 30 件挙げさせ、同じ条件で担当者が分類とキーワードで探した 30 件と比べる。重ならなかった件を両方とも読み、AI が拾えなかった型（別の言い方・別の分類）を検索式に足す。

## 限界・その後

課題は 510 件で、業務 8 種に分けると 1 種あたりの件数は多くない。評価した模型と実行環境は投稿の時点のもので、成績はすぐに古くなる。業務ごとの点数や模型ごとの順位は、本項では要旨の範囲を超えて確かめていないため書かない。対象の国・言語の内訳も要旨からは分からない。
