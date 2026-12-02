---
id: cross-field-opportunity-analysis
title: 異分野の技術機会の分析（機能の階層化・トピック・生成 AI）
title_en: Cross-field Technology Opportunity Analysis
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 事業開発]
level: 応用
tags: [研究開発, 生成AI, テキスト分析, 機械学習, 韓国]
origin: Kim・Park・Lee（2026、Advanced Engineering Informatics 70）
related: [topic-modeling, function-based-opportunity-discovery, rag-opportunity-analysis, llm-patent-analysis, patent-text-similarity, llm-hallucination, rd-theme-selection]
sources:
  - title: 'Kim, J., Park, S., Lee, S. Technology opportunity analysis for creating innovative solutions: A framework for cross-field insights using patent data. Advanced Engineering Informatics 70, 104116 (2026)'
    url: https://doi.org/10.1016/j.aei.2025.104116
    accessed: 2026-12-02
  - title: Seoul National University 研究者情報ページ（同論文の書誌・要旨・キーワード）
    url: https://snu.elsevierpure.com/en/publications/technology-opportunity-analysis-for-creating-innovative-solutions-2/
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [topic-modeling]
  complements: [rag-opportunity-analysis]
  limited_by: [llm-hallucination]
method:
  questions:
    - ある分野の技術課題を解くのに、ほかの分野のどの技術の知識が使えるか
    - 異分野の知識を組み合わせると、どんな研究開発の解決案が考えられるか
  input:
    required: [複数の分野にまたがる特許の本文, 解きたい技術課題と、それに当たる機能]
    optional: [トピックの種にする機能の語（ラベル）]
  output:
    - 分野と機能の 2 軸で並べた、特許の知識の階層
    - 元の特許の文に戻れる、文の単位の技術機会の一覧
    - 特許の根拠を添えた、研究開発の解決案の候補
  suitable_for:
    - 技術者が、自分の分野の課題を他分野の知識で解く手がかりを探す
    - 発想の会議に、根拠つきの異分野の事例を持ち込む
  unsuitable_for:
    - 解決案の実現性・権利の自由度の判断
    - 分野をあらかじめ絞ったうえでの網羅的な動向の把握
  quality_checks:
    - 抽出した技術機会が、元の特許の文と合っているかを読んで確かめる
    - 生成 AI の解決案に付いた根拠の特許が実在し、その内容を言っているかを確かめる
    - 専門家の評価とデータによる評価の両方で、候補の妥当性を見る
  human_judgment:
    - 解きたい課題をどの機能として表すか
    - 種にする機能の語と、参照する分野の選び方
    - 解決案のうち、どれを試作・検討に進めるか
---
# 異分野の技術機会の分析（機能の階層化・トピック・生成 AI）

## 概要

ある分野の技術者が抱える具体的な技術課題について、ほかの分野の特許にある細かい知識を引いてきて解決の手がかりにする分析の枠組みである。特許の知識を「参照する分野」と「機能」の 2 軸で階層に並べ、半教師ありのトピックモデルで文の単位の技術機会を取り出し、大規模言語モデル（LLM: Large Language Model）にその機会を種として渡して、特許の根拠つきの解決案を作らせる。韓国のソウル大学の Kim・Park・Lee が 2026 年に発表した（以下、要旨による）[S1][S2]。

## 使う場面

研究開発の現場で「この性能の壁を越えたいが、自分の分野の中では手が尽きた」というときに使う。著者らは、これまでの技術機会の分析が一つか少数のあらかじめ選んだ分野だけを見ており、取り出す機会の粒度が粗く、人の読み解きに頼っていたことを問題にしている [S2]。この枠組みは、分野をまたぎ、かつ細かい粒度で機会を出すことを狙う。

## 進め方

1. 解きたい課題を機能として表し、関係する分野の特許を集める（集め方の細部は要旨に無い。未検証）
2. 特許の知識を「参照する分野」と「機能」の 2 軸で階層に整理し、細かい粒度の機会が取り出せる形にする [S2]
3. 繰り返し使える機能の語（ラベル）を種にした半教師ありのトピックモデルとネットワーク分析で、文の単位の技術機会を取り出す。各機会は元の特許の文までたどれる [S2]。要旨のキーワードには BERTopic と特許向けの文の埋め込み（PatentSBERTa）が挙がっている [S2]
4. 取り出した機会を根拠の種として LLM に渡し、特許の証拠を添えた研究開発の解決案を複数作らせる [S2]
5. 結果をデータによる方法と専門家による方法の両方で確かめる [S2]

## 具体例

論文は、身に着ける機器（ウェアラブル機器）の小型化を事例にしている [S2]。使い方の例を挙げると、「小さな筐体で熱を逃がす」という機能について、スマートフォン・航空機の電子機器・医療用の埋め込み機器の特許から放熱の文を取り出し、それを種に LLM が「薄い蒸気室と筐体の一体化」のような解決案を、元の特許の文を添えて示す、という流れになる（架空の例）。件数や精度の数値は要旨に無く、確かめていない（未検証）。

## 読み方と限界

出てくるのは「他分野でこう解いている」という手がかりであり、自分の製品で使えるかは別に確かめる。LLM の解決案は根拠の特許に結び付けられているが、根拠の読み違いや言い過ぎは起こりうるので、根拠の文を人が読む。分野と機能の軸の取り方で見える機会が変わるため、軸を決めた理由を記録しておく。他分野の特許の技術を使う案は、その特許の権利が生きているかを侵害予防の観点で別に調べる。

## 関連

機能の似かよりから技術の新しい用途を探す方法は「技術→用途」の向きで探すのに対し、この枠組みは「課題→他分野の技術」の向きで探す。根拠つきの生成（RAG: Retrieval-Augmented Generation）で発明の検討を支える方法とは、LLM に根拠の特許を渡して案を作らせる点が共通し、併せて使える。トピックモデルの選び方と読み方は、トピックモデルの項目を参照。
