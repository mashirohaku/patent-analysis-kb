---
id: patent-ontology
title: 特許の知識グラフ（オントロジー）の構築
title_en: Patent Ontology and Knowledge Graph Construction
type: 分析手法
stage: [前処理, 分析]
purpose: [研究開発, 事業開発, 知財実務]
level: 応用
tags: [テキスト分析, 機械学習, 特許分類, データ整備, 中国]
origin: Teng・Wang ほか（2024、機能・対象・特性の三つ組）、Wang ほか（2026、FOPNet）、Qiu・Zhou（2026、多層の技術分野オントロジー）
related: [sao-analysis, patent-text-similarity, ipc, text-mining, custom-classification, function-based-opportunity-discovery, technology-convergence, llm-patent-analysis]
sources:
  - title: Enhancing semantic text similarity with functional semantic knowledge (FOP) in patents（Teng, Wang, Zhao, Hu, Jin, Journal of Informetrics 18(1), 2024）
    url: https://ideas.repec.org/a/eee/infome/v18y2024i1s1751157723000925.html
    accessed: 2026-12-02
  - title: "FOPNet: A comprehensive functional semantic knowledge graph for deep technical analysis in patents（Wang ほか, World Patent Information 84, 2026）"
    url: https://doi.org/10.1016/j.wpi.2026.102427
    accessed: 2026-12-02
  - title: A Multilayered Approach to Constructing a Patent Field of Technology Ontology（Qiu, Zhou, ACM Transactions on Knowledge Discovery from Data 20(5), 2026）
    url: https://doi.org/10.1145/3803791
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  alternative_to: [sao-analysis]
  complements: [patent-text-similarity]
  requires: [ipc]
method:
  questions: [特許の中で、どの対象にどんな機能を果たし、どの特性を変えているか, 既存の特許分類では表しにくい分野をまたぐ技術の概念はどれか, 機能の面で近い特許はどれか]
  input:
    required: [母集団の文章（題名・要約・請求項のどれか）]
    optional: [国際特許分類（IPC）, 百科事典などの外部の知識, 学習用に人が付けた固有表現の正解データ]
  output: [機能・対象・特性の三つ組の一覧, 三つ組をつないだ知識グラフ, 固定の層と変わる層からなる技術概念の階層]
  suitable_for: [機能の面での特許の類似度計算と検索, 分類の境界をまたぐ技術概念の把握, 独自分類や機能比較の土台づくり]
  unsuitable_for: [少数の特許の権利範囲の判断, 抽出モデルの学習データが無い分野でのそのままの適用, グラフの形だけから技術の価値を言うこと]
  quality_checks: [抽出した三つ組を抜き取りで原文と突き合わせる, 抽出モデルの精度を自分の分野の正解データで測る, 同じ意味の概念が別の節点に分かれていないか確かめる]
  human_judgment: [三つ組や層の定義, 概念の名寄せと階層の切り方, どの関係を分析に使うか]
---
# 特許の知識グラフ（オントロジー）の構築

## 概要

特許の文章から技術の概念と概念どうしの関係を取り出し、節点と辺のつながり（知識グラフ）や、概念の階層（オントロジー）として整理する手法である。代表的な型は 2 つある。1 つは「機能（Function）・対象（Object）・特性（Property）」の三つ組（FOP）で、何に何をして、どの性質を変えるかを表す [S1][S2]。もう 1 つは、特許分類に基づく固定の層と、特許の文章から取り出した概念でできる変わる層を重ねた、多層の技術分野オントロジーである [S3]。

## 使う場面

- 機能の面で似た特許を探したい、または類似度を測りたいとき。FOP の研究は、特許の意味の類似度の判定と特許の検索への適用を示した [S1]。
- 国際特許分類（IPC: International Patent Classification）では表しにくい、分野をまたぐ新しい技術の概念をつかみたいとき。多層のオントロジーの研究では、変わる層の概念の半分以上が複数の技術分野にまたがった [S3]。
- 独自分類や機能比較の前に、母集団の技術要素を共通の形にそろえておきたいとき。

## 進め方

1. 文章の単位を決める。多層のオントロジーの研究は、公開の特許データにある英語の題名を使った [S3]。
2. 三つ組や概念を取り出す。固有表現の抽出モデル（文中から決まった種類の語句を拾うモデル）を特許向けに学習させて使う。多層のオントロジーの研究は、特許向けに作った抽出モデル（PatentNER）を使った [S3]。FOPNet も、機能・対象・特性の抽出に学習済みの抽出モデルを使い、学習データ作りに生成 AI を補助に使ったと紹介されている（未検証）。
3. 固定の土台を置く。多層のオントロジーでは、IPC を百科事典の情報で補ったものを固定の層とした [S3]。
4. 概念をまとめて階層にする。同じ研究は、密度に基づくクラスタリングと階層型のクラスタリングを組み合わせて変わる層の階層を作った [S3]。
5. つながりを使って分析する。三つ組の埋め込みの平均を類似度の判定に使う、IPC と組み合わせる、特許向けに学習したベクトルを使う、といった組み合わせで類似度の判定がよくなったと報告されている [S1]。

出力は、三つ組の一覧、知識グラフ、技術概念の階層である。

## 具体例

FOP の研究は、特許の意味の類似度を測る基準のデータを 2 種類（対の一致を判定するものと、順位を付けるもの）作って公開し、FOP に基づく方法を評価した（要旨による）[S1]。FOPNet はこの三つ組を大きな知識グラフに広げ、技術の深い分析に使えるようにしたものである [S2]。FOPNet について、従来のキーワードや主語・動作・目的語の構造（SAO）による方法より検索の精度が上がったとする紹介があるが、数値は原典で確かめていない（未検証）。

（架空の例）断熱材の特許で「（機能）抑える・（対象）熱の伝わり・（特性）熱伝導率」という三つ組が取れれば、建材と電池の部材のように分類の離れた特許を、同じ機能の特許として並べられる。

## 読み方と限界

- 抽出モデルの精度が結果を左右する。学習データの分野と違う分野では、取りこぼしや誤った三つ組が増えるおそれがある。抜き取りで原文と突き合わせる。
- 同じ意味の概念が別の節点になると、つながりが切れて見える。名寄せと階層の切り方は人が決める。
- 研究の多くは英語の特許での報告である。日本語の特許に当てはめるときは、抽出モデルを日本語で用意する必要がある。
- グラフのつながりの多さは、技術の重要さや権利の強さを表さない。

## 関連

sao-analysis は主語・動作・目的語の構造を取り出す手法で、FOP は特性の情報を加えてその不足を補う案として出された [S1]。機能の近さで特許どうしの距離を測るときは patent-text-similarity と組み合わせる。土台の分類は ipc を参照する。取り出した概念は custom-classification や function-based-opportunity-discovery の材料になる。
