---
id: knowledge-flow-analysis
title: 技術知識の流れによる基盤の特許の探索
title_en: Fundamental Patent Exploration Based on Technology Knowledge Flow
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略]
level: 応用
tags: [テキスト分析, 引用, 価値評価, 研究開発, 韓国]
origin: Song・Kim・Yoon（2025、EPJ Data Science。韓国・東国大学校）
related: [sao-analysis, main-path-analysis, citation-analysis, forward-citations, generality-originality, technology-trend-workflow, rd-theme-selection, text-mining]
sources:
  - title: Song, Kim, Yoon, Development of a fundamental patent exploration methodology based on technology knowledge flow（EPJ Data Science, 2025）
    url: https://doi.org/10.1140/epjds/s13688-025-00598-y
    accessed: 2026-12-02
  - title: OpenAlex の書誌と要旨（doi:10.1140/epjds/s13688-025-00598-y）
    url: https://api.openalex.org/works/doi:10.1140/epjds/s13688-025-00598-y
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [sao-analysis]
  alternative_to: [main-path-analysis]
  complements: [citation-analysis]
method:
  questions: [この分野の技術課題の解決の土台になった特許はどれか, 技術課題どうしの間で知識はどう受け渡されてきたか]
  input:
    required: [対象の分野の特許の請求項, 出願日]
    optional: [ファミリーや出願国など市場性を測る書誌, 引用（従来の方法と比べるため）]
  output: [請求項から取り出した主語・動作・目的語（SAO）の一覧, 技術課題のまとまりを節点とする知識のネットワーク, 5 つの性質を合わせた特許ごとの基盤の点数と順位]
  suitable_for: [研究開発の企画で押さえるべき土台の特許を探す, 引用が少ない新しい分野や国の特許の重み付け, 技術課題ごとの系譜の説明]
  unsuitable_for: [権利の有効性や侵害の判断, 特許の金銭的な価値の算定, 請求項が短く SAO が取り出しにくい母集団]
  quality_checks: [取り出した SAO を抜き取りで読み、誤りを確かめる, 技術課題のまとまりに人が名前を付けられるか, 上位の特許を読み、なぜ土台と言えるかを説明できるか, 被引用数による順位と比べて差の理由を確かめる]
  human_judgment: [母集団の範囲, 技術課題のまとまりの名付けと粒度, 5 つの性質の重みを自動の重みのまま使うか]
---
# 技術知識の流れによる基盤の特許の探索

## 概要

請求項の文から技術の中身を取り出し、技術課題どうしの間の「知識の流れ」をネットワークにして、分野の土台になった特許（基盤の特許）を探す手法である。韓国・東国大学校の Song・Kim・Yoon が 2025 年に EPJ Data Science で提案した [S1][S2]。従来の基盤の特許の探し方が引用のネットワークと書誌に頼っていたのに対し、技術の中身と課題の解決の流れから評価する点が新しいとされる。以下は要旨による [S2]。

## 使う場面

- 研究開発の企画で、ある技術課題の解決の土台になった特許を押さえたいとき
- 引用がまだ少ない新しい分野や、引用の付け方が国で違う母集団で、被引用数だけに頼らず重要な特許を挙げたいとき
- 技術課題ごとに、どの特許からどの特許へ知識が受け継がれたかを説明したいとき

## 進め方

要旨から読める流れは次のとおりである [S2]。各段の計算の細部（SAO をつなぐ条件、まとまりを作るアルゴリズム、性質ごとの指標の式）は全文で確かめていない（未検証）。

1. 対象の分野の特許を集め、請求項から主語・動作・目的語（SAO: Subject-Action-Object）の構造を取り出す。これを技術の知識の単位とし、その受け渡しを知識の流れと定める
2. ネットワークのモジュラリティ（まとまりの強さ）の分析で技術課題のまとまりを見つけ、技術の知識のネットワークを作る
3. 各特許を 5 つの性質で評価する。先駆性・応用の広さ・独創性・市場性・ネットワーク内での経路依存性である
4. 5 つの性質をエントロピー法（ばらつきの大きい指標ほど重くする自動の重み付け）で合わせ、特許ごとに基盤の点数を出す
5. 点数の上位の特許を読み、どの技術課題の土台かを説明する

## 具体例

論文は CO2（二酸化炭素）の回収の技術と、腕時計型のウェアラブル機器の技術の 2 つで事例を示し、従来の方法より技術課題の解決の観点から基盤の特許をよく見つけられたと述べる [S2]。精度の数値は要旨に無い（未検証）。

（架空の例）全固体電池の母集団で、請求項の SAO から「固体電解質が界面抵抗を下げる」「被覆層が副反応を抑える」などを取り出し、界面の課題のまとまりを作る。被引用数では中位の特許が、界面の課題の多くの後続の特許へ知識を渡す起点として上位に来れば、研究者に読ませる候補になる。

## 読み方と限界

- 点数は「技術課題の解決の流れの起点らしさ」であり、権利の強さや金銭的な価値ではない
- SAO の取り出しの精度が結果を左右する。請求項の書き方は国や代理人で違い、英語以外の請求項では言語処理の質も問題になる
- エントロピー法の重みはデータのばらつきで決まり、目的に照らした重要さとは一致しない。経営判断に使うなら人が重みを見直す
- 2 分野の事例での提案であり、他の分野で同じように働くかは確かめられていない

## 関連

主経路分析（main-path-analysis）が引用の流れの太い道から節目の特許を選ぶのに対し、この手法は請求項の中身の流れから選ぶ。同じ問いに別の材料で答えるため、両方の結果を突き合わせると読み違いを減らせる。SAO の取り出しは sao-analysis、引用による従来の見方は citation-analysis と forward-citations、独創性の考え方は generality-originality を参照。
