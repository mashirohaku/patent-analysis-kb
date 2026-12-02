---
id: convergence-prediction
title: 技術融合の予測と要因の分析（グラフの機械学習・時系列ネットワーク）
title_en: Technology Convergence Prediction with Graph Learning and Temporal Network Models
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 事業開発]
level: 応用
tags: [機械学習, テキスト分析, 統計, 研究開発, 新規事業, 国際]
origin: Zhu・Motohashi（2022、グラフ畳み込みネットワークによる融合の監視）。Lu・Yan・Yang・Xing（2026、BTERGM による融合の形成の要因）
related: [technology-convergence, patent-text-similarity, embedding-clustering, ipc, gtm-technology-opportunity, patents-as-leading-indicator, technology-trend-workflow, rd-theme-selection]
sources:
  - title: Zhu, Motohashi, Identifying the technology convergence using patent text information - A graph convolutional networks (GCN)-based approach（Technological Forecasting and Social Change 176, 121477, 2022）
    url: https://doi.org/10.1016/j.techfore.2022.121477
    accessed: 2026-12-02
  - title: IDEAS/RePEc の書誌と要旨（Zhu, Motohashi 2022）
    url: https://ideas.repec.org/a/eee/tefoso/v176y2022ics0040162522000099.html
    accessed: 2026-12-02
  - title: Lu, Yan, Yang, Xing, Uncovering the formation dynamics of technology convergence - A multi-dimensional BTERGM approach integrating static and temporal mechanisms（Information Processing & Management, 104699, 2026）
    url: https://doi.org/10.1016/j.ipm.2026.104699
    accessed: 2026-12-02
  - title: Yang, Liu, Chen, Lu, Integrating persistence process into the analysis of technology convergence using STERGM（Journal of Informetrics 19(1), 101632, 2025）
    url: https://doi.org/10.1016/j.joi.2024.101632
    accessed: 2026-12-02
  - title: IDEAS/RePEc の書誌と要旨（Yang ほか 2025）
    url: https://ideas.repec.org/a/eee/infome/v19y2025i1s1751157724001445.html
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  alternative_to: [technology-convergence]
  complements: [patent-text-similarity, embedding-clustering]
method:
  questions: [どの技術分野どうしがこれから融合しそうか, 融合はどちらの分野がどちらへ入り込む形で進んでいるか, 分野どうしのつながりが生まれる・続く・強まるのは何によるか]
  input:
    required: [対象の分野の特許の本文（要約・請求項）と技術の語, 年ごとの分野どうしのつながり（分類の共起など）]
    optional: [引用, 分野の属性（件数・出願人の数など、要因を見るため）]
  output: [特許と技術の語のベクトル, ベクトルから作る融合の度合いの指標, 将来つながる分野の組の予測と当たりの度合い（F1 など）, つながりの形成と持続に効く要因の推定値]
  suitable_for: [融合の兆しを早めに見つける監視, 融合の向き（どちらがどちらに応用されるか）の説明, 研究開発や新規事業の候補の絞り込み]
  unsuitable_for: [融合した先の市場の大きさや事業性の判断, 1 件ごとの特許の権利の判断, 学習に使える年数の少ない新しい分野]
  quality_checks: [予測の当たりを過去の年で区切って確かめたか（未来の情報を学習に入れていないか）, 分類の共起による従来の方法と比べて結果がどう違うか, 予測された組の特許を読み、融合と言える中身があるか]
  human_judgment: [融合を見る分野の組と分類の粒度, 指標の閾値, 予測の候補を研究開発や事業の検討に回すかどうか]
---
# 技術融合の予測と要因の分析（グラフの機械学習・時系列ネットワーク）

## 概要

技術融合（もとは別々だった技術分野が結び付くこと）を、分類の共起の件数で事後に数えるのではなく、機械学習や統計のネットワークモデルで早めに捉え、どの要因で起きるかを説明する手法の群である。一つは、特許の文章からグラフ畳み込みネットワーク（GCN: Graph Convolutional Network）で特許と技術の語のベクトルを学習し、融合の度合いの指標を作るもので、Zhu と Motohashi が 2022 年に示した [S1][S2]。もう一つは、分野のつながりの時間の変化を指数ランダムグラフモデル（ERGM: Exponential Random Graph Model）の時系列版で表し、つながりが生まれる仕組みを推定するもので、Lu・Yan・Yang・Xing が 2026 年に BTERGM という形を提案した [S3]。

## 使う場面

- 研究開発や新規事業の企画で、これから結び付きそうな分野の組を早めに挙げたいとき
- 融合がどちらの分野からどちらへの応用として進んでいるかを説明したいとき
- 融合を促す要因（分野の大きさ、既存のつながり、共通の出願人など）を確かめ、政策や投資の判断に使いたいとき

## 進め方

GCN による方法（要旨による [S2]。グラフの節点と辺の定め方は全文で未確認。未検証）

1. 対象の 2 分野の特許を集め、本文から技術の語を取り出す
2. 特許と技術の語のグラフで GCN を学習し、特許と語のベクトルを得る
3. ベクトルから融合の度合いの指標を作る。要旨では、分野をまたぐ引用や国際特許分類（IPC）の共起に基づく従来の方法より良い結果だったとする
4. 語（下位の分野）ごとに融合への寄与を見て、どの部分が融合を引っ張るかを読む

時系列ネットワークモデルによる方法

1. 分野を節点、年ごとの分野どうしのつながりを辺とするネットワークを年ごとに作る（節点と辺の定義は全文で未確認。未検証）
2. つながりが生まれる確率を、ネットワークの形（推移性など）と分野の属性、前の年の状態で説明するモデルを当てはめる。BTERGM は静的な仕組みと時間の仕組みを合わせて扱うとされる [S3]（題名による。中身は未検証）
3. 推定した要因の効き方を読み、次の年のつながりを予測する

同じ研究グループの前の研究は、つながりの「形成」だけでなく「持続」も別の過程として扱う分離型のモデル（STERGM）を乳がん治療薬の特許 10 年分に当て、形成と持続で効く要因が違うこと、両方を合わせた予測の F1 が 69.54% だったことを報告している [S4][S5]。

## 具体例

Zhu と Motohashi は人工知能（AI）と分散型台帳技術（DLT）の融合を事例とし、融合は主に AI を DLT に応用する向きで進んでいたと報告した [S2]。

（架空の例）画像認識とロボットの把持の 2 分野で、年ごとの分野のつながりに時系列モデルを当てると、両分野に共通する出願人が多い年ほど翌年につながりが生まれやすいと推定される。この結果から、共通の出願人の動きを監視の対象に加える。

## 読み方と限界

- 予測は過去のつながりの型の延長であり、規制や市場の急な変化による融合は捉えにくい
- 学習や評価で未来の年の情報を混ぜると、当たりが過大に見える。年で区切って確かめる
- 融合の指標の大きさは「中身が近づいた度合い」であり、事業として成り立つかは別に確かめる
- BTERGM の論文は要旨が公開の API で取れず、題名と書誌だけで確かめている

## 関連

分類の共起や引用で融合を数える基本の方法は technology-convergence にある。この手法は同じ問いに機械学習と統計モデルで答える別の手段である。文献どうしの技術の距離を埋め込みで測る patent-text-similarity や embedding-clustering と組み合わせると、融合の度合いを文章の中身から確かめられる。機会の候補を地図で探す gtm-technology-opportunity も参照。
