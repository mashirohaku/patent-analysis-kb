---
id: sao-analysis
title: '主語・動作・目的語（SAO）の構造の抽出と機能の比較'
title_en: 'Subject-Action-Object (SAO) Analysis of Patents'
type: 分析手法
stage: [前処理, 分析]
purpose: [研究開発, 事業開発, 知財実務]
level: 応用
tags: [テキスト分析, 機械学習, 研究開発, 新規事業, 韓国]
origin: '特許の文から主語・動作・目的語を取り出す研究は 2000 年代に始まり、韓国の研究者（Yoon と Kim 2011、Park ほか 2011 など）が動向・侵害・類似度の分析に広げた'
related: [text-mining, gtm-technology-opportunity, function-based-opportunity-discovery, patent-ontology, problem-solution-matrix, patent-text-similarity, technology-roadmap, llm-patent-analysis]
sources:
  - title: 'Wang, J. ほか (2022) Technology opportunity discovery based on patent analysis: a hybrid approach of subject-action-object and generative topographic mapping. Technology Analysis & Strategic Management 36(9)'
    url: https://doi.org/10.1080/09537325.2022.2126306
    accessed: 2026-12-02
  - title: 'Lim, J., Choi, S., Lim, C. & Kim, K. (2017) SAO-Based Semantic Mining of Patents for Semi-Automatic Construction of a Customer Job Map. Sustainability 9(8), 1386'
    url: https://www.mdpi.com/2071-1050/9/8/1386
    accessed: 2026-12-02
  - title: 'Yoon, J. & Kim, K. (2011) Identifying rapidly evolving technological trends for R&D planning using SAO-based semantic patent networks. Scientometrics 88(1), 213-228（書誌のみ確認）'
    url: https://doi.org/10.1007/s11192-011-0383-0
    accessed: 2026-12-02
  - title: 'Park, H., Yoon, J. & Kim, K. (2011) Identifying patent infringement using SAO based semantic technological similarities. Scientometrics 90(2), 515-529（書誌のみ確認）'
    url: https://doi.org/10.1007/s11192-011-0522-7
    accessed: 2026-12-02
  - title: 'Jung, J., Kim, S. & Yoon, B. (2025) A data-driven approach to establishing a patent strategy by generating a patent map based on generative topographic mapping. Technological Forecasting and Social Change 220, 124325'
    url: https://doi.org/10.1016/j.techfore.2025.124325
    accessed: 2026-12-02
  - title: 'Feng, J. & Liu, Z. (2025) Identifying potential technology opportunities for coal bed methane exploitation via patent analysis. Sustainable Futures, 100488'
    url: https://doi.org/10.1016/j.sftr.2025.100488
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  precedes: [gtm-technology-opportunity]
  complements: [problem-solution-matrix, patent-ontology]
method:
  questions: [特許の文に書かれた「何が・何をするか」はどんな組み合わせか, 機能の点で似た特許・製品はどれか, 時期を追うと新しく現れた機能はどれか]
  input:
    required: [特許の本文（要約・背景・発明の概要・実施形態など）, 文から SAO を取り出す構文解析器]
    optional: [同義語の辞書や語の埋め込み（似た表現をまとめる）, 出願年（時期の比較）, 特許分類（母集団の範囲）]
  output: [特許ごとの SAO の組の一覧, 動作＋目的語（AO）を単位にした機能の一覧, SAO の重なりによる特許どうしの類似度, 特許×SAO（トピック）の行列]
  suitable_for: [語の出現より細かく、技術の機能や手段を比べたいとき, 技術機会の地図や機能の似かよりの分析の入力を作る, 顧客の行為や用途の候補を特許から拾う]
  unsuitable_for: [請求項の権利範囲の判断（侵害の判断そのもの）, 前処理と専門家の確認なしの全自動の分析]
  quality_checks: [抽出した SAO を抜き取りで読み、主語と目的語の取り違えや切れた語を確かめる, 「有する」「含む」のような構成を表すだけの動作を除いたか, 似た表現のまとめ方を変えても結果が大きく変わらないか]
  human_judgment: [残す主語・動作の種類の決め方, 不要語の一覧, 似た SAO をまとめる粒度, 結果を機能や用途として読み解くこと]
---
# 主語・動作・目的語（SAO）の構造の抽出と機能の比較

## 概要

特許の文を構文解析し、「主語（S）が動作（A）で目的語（O）に働く」という三つ組を取り出して、技術の機能や手段の単位にする手法である。単語の出現の頻度では「ポンプ」と「流体」が同じ文書にあることしか分からないが、SAO なら「ポンプが流体を送る」という関係まで残る。Lim ほかは、動作が主語と目的語を結ぶ形を、手段と目的の関係を抽象化したものとして扱っている [S2]。

## 使う場面

- 機能の点で似た特許や製品を探し、技術の新しい用途の候補を出すとき
- 技術の動向や競合の動きを、語より細かい「何をする技術か」の単位で追うとき [S3]
- 特許どうしの技術の近さを測り、侵害の疑いのある特許の候補を絞るとき [S4]（判断そのものは請求項で行う）
- 技術機会の地図（GTM）の入力として、特許×トピックの行列を作るとき [S1][S5]

## 進め方

1. 母集団を決め、本文の項目を選ぶ。Lim ほかは要約・技術分野・背景・発明の概要・実施形態の 5 か所を使った [S2]
2. 構文解析で SAO を取り出す。Lim ほかは約 5,300 件の米国特許から約 77 万の SAO を得た [S2]
3. 目的に合わない組を落とす。Lim ほかは、主語を人や体に関わるものに限り、動作を技術・構成・感情の種類に分け、不要語を除いた [S2]
4. 似た表現をまとめる。単数と複数をそろえ、語の辞書や語の埋め込みで近い動作＋目的語を一つにした [S2]
5. 目的に応じて使う。機能の一覧を作る、特許×SAO の行列から類似度を測る、時期ごとに比べて新しい機能を見つける、などである
6. 専門家が結果を読み、関係の無い組を外して解釈する [S2]

## 具体例

Lim ほかは、掃除機の米国特許を 3 つの時期に分け、SAO から顧客が掃除で行う行為を 8 段階に並べた表を半自動で作った。10 年を通して行為の骨格はほぼ変わらず、ロボット掃除機に伴う「表示を読む」のような新しい行為が後の時期に現れた。製品の担当者と試験機関の専門家が、ほぼ全ての行為を拾えていると評価した [S2]。Wang ほかは、炭層メタンの採取の技術で SAO から技術の構成要素とトピックを取り出し、GTM の地図に載せて機会を探した [S1]。同じ研究の流れの Feng と Liu（2025）は、同じ分野を特許分類と GTM で分析しており、書誌レコードの範囲では SAO を使ったかは確かめられなかった [S6]。

## 読み方と限界

- 抽出の精度は解析器と文の書き方に左右される。特許の長い文では、主語と目的語の取り違えが起きやすい（未検証）
- 不要語を自動で除く決定的な方法は無く、分析者の試行錯誤が残ると Lim ほかは述べている [S2]
- 1 つの製品群でしか確かめていない研究が多く、他の分野にそのまま効くかは分からない [S2]
- SAO の重なりで測る類似度は技術の近さの目安であり、権利範囲の重なりではない。侵害の判断は請求項の分析（claim-analysis）で行う
- Yoon と Kim、Park ほかの論文は書誌のみを確かめ、手順の細部は確かめていない [S3][S4]

## 関連

SAO を入力に空白を探す方法は gtm-technology-opportunity、機能の似かよりから用途を探す方法は function-based-opportunity-discovery、機能・対象・特性の三つ組で知識グラフを作る方法は patent-ontology を参照。語の共起による分析は text-mining、課題と手段の表は problem-solution-matrix にある。
