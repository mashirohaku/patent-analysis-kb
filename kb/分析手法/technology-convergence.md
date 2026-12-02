---
id: technology-convergence
title: 技術融合の分析（分類の共起）
title_en: Technology Convergence Analysis
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 事業開発, 経営戦略]
level: 応用
tags: [特許分類, 新規事業, 研究開発, 統計]
origin: Curran と Leker（2011、IPC の共起による融合の監視）ほか
related: [cpc, ipc, patent-map, whitespace-analysis, technology-life-cycle, classification-revision]
sources:
  - title: Curran and Leker, Patent indicators for monitoring convergence - examples from NFF and ICT（検索結果上の書誌）
    url: https://www.researchgate.net/publication/240427430_Patent_indicators_for_monitoring_convergence_-_examples_from_NFF_and_ICT
    accessed: 2026-11-29
  - title: A Study on Dynamic Patterns of Technology Convergence with IPC Co-Occurrence-Based Analysis（3D プリンティングの例、Sustainability 2020）
    url: https://www.mdpi.com/2071-1050/12/7/2655
    accessed: 2026-11-29
  - title: 'Caviggioli, Technology fusion: Identification and analysis of the drivers of technology convergence using patent data, Technovation 55-56, 22-32, 2016（要旨）'
    url: https://doi.org/10.1016/j.technovation.2016.04.003
    accessed: 2026-12-02
  - title: 'Kim and Kim, On A Patent Analysis Method for Technological Convergence, Procedia - Social and Behavioral Sciences 40, 657-663, 2012（要旨）'
    url: https://doi.org/10.1016/j.sbspro.2012.03.245
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-12-02
relations:
  requires: [ipc, cpc]
  precedes: [patent-map, whitespace-analysis]
  complements: [technology-life-cycle]
  limited_by: [classification-revision]
method:
  questions: [離れた分野の技術が交わり始めているか, 自社の技術分野はどの隣接分野と近づいているか, 分類が交わる提携先の候補はどこか, どの分類の組み合わせがいつ初めて現れたか, どんな特徴の分野どうしが融合しやすいか]
  input:
    required: [特許ごとの分類コード（IPC や CPC のサブクラスなど粒度をそろえる）]
    optional: [候補の組み合わせの特許の本文・請求項, 出願日（組み合わせの初出を決めるため）, 分野どうしの引用（知識の流れを見るため）, 共同出願の有無]
  output: [分類×分類の共起表, 共起の行列・ネットワーク図, 融合が進む組み合わせの候補の一覧, 分類の組み合わせの初出の一覧, 融合の強さ・速さ・広がりの値とそれを軸にした管理用の表]
  suitable_for: [異業種からの参入や新しい用途の芽の早期発見, 自社の技術分野と隣接分野の近づきの把握, 提携先の候補探し, 新しい技術領域が生まれやすい分野の見当づけ]
  unsuitable_for: [融合の証明（共起は手がかりにとどまる）, まだ分類が無い新しい概念の把握]
  quality_checks: [期待される共起の件数と比べて補正したか, 分類の改訂や付与方針の変化による見かけの増減でないか, 候補の特許を読み技術が混ざっているか確かめる]
  human_judgment: [分類コードの粒度の決め方, 期間の区切り方, 候補が本当に融合しているかの判断]
---
# 技術融合の分析（分類の共起）

## 概要

別々の分野だった技術が一つの製品や発明の中で結びつく現象（技術融合）を、特許に付く分類コードの組み合わせから数える手法である。同じ特許に、本来は離れた二つの分野の分類が一緒に付いていれば、その二つの分野が交わり始めている手がかりになる。Curran と Leker は、国際特許分類（IPC: International Patent Classification）の共起を融合の指標とする監視の考え方を提示し、栄養機能食品と情報通信の二つの分野に当てはめた [S1]。

## 使う場面

- 異業種からの参入や、新しい用途の芽を早めに見つけたいとき
- 自社の技術分野が、どの隣接分野と近づいているかを把握したいとき
- 提携先の候補を、「分類が交わる相手」という切り口で探したいとき

## 進め方

1. 対象の分野と期間を決め、母集団を作る。入力は特許ごとの分類コード（IPC や共通特許分類 CPC のサブクラスなど、粒度をそろえる）
2. 特許ごとに、付いている分類コードを重複なく並べる。サブクラス（4 桁、例: H01M）まで丸めると、数が多すぎず解釈しやすい
3. 同じ特許に付いた分類コードの組み合わせを数え、分類×分類の共起表をつくる
4. 期間を区切って（例: 5 年ごと）共起件数を比べる。件数の増え方が大きい組み合わせが、融合が進む組み合わせの候補
5. 期待される共起の件数と比べる指標（共起の偏り）を計算する。件数の多い分類は偶然でも一緒に付きやすいので、補正が要る
6. 候補の組み合わせの特許を読み、本当に技術が混ざっているかを確かめる。出力は共起の行列・ネットワーク図と候補の一覧

共起の件数を数える基本形のほかに、次の発展形がある。

- **新しい組み合わせの初出を数える**: Caviggioli は、それまで一緒に付いたことのない IPC のサブクラスの組み合わせが初めて一つの特許に現れた時点を「新しい融合」とみなした。欧州特許庁（EPO）の 1991〜2007 年の出願で融合を特定し、分野の特徴が融合の起きやすさにどう効くかを、生存時間（デュレーション）モデルで調べている [S3]（要旨による）。
- **引用と分類の共起を組み合わせる**: Kim と Kim は、分野どうしの特許の引用を知識の流れとみなすネットワーク分析と、分類の共起（同じ特許に複数の分類が付くこと）による融合の強さ・速さ・広がりの計測の 2 段で融合を見る方法を提案した。これらの値を軸にした 2 種類の表（ポートフォリオ行列）で、融合する技術を管理する使い方も示している [S4]（要旨による。各値の計算式は未検証）。

## 具体例

3D プリンティングの特許を IPC の共起で分析し、融合の動的な変化を調べた研究がある [S2]（内容は題名と要旨の範囲で、結果の数値は確認していない。未検証）。

Caviggioli の分析では、分野どうしの引用（クロス引用）が多い近い分野、技術の範囲が広い分野、企業どうしの共同出願から生まれた特許で、新しい融合が起きやすかった。反対に、関わる技術が複雑なほど融合は起きにくく、それまでの研究と逆の結果になったと報告している [S3]（要旨による）。融合が起きやすい分野の特徴が分かれば、新しい技術領域が生まれる場所の見当をつける手がかりになる。

（架空の例）電池の母集団で、H01M（電池）と G06N（機械学習）が同時に付く特許が、5 年ごとに 12 件、40 件、210 件と増えたなら、「電池の設計や劣化予測に機械学習が入り込んだ」という仮説を立てられる。その後、210 件の請求項を読んで確かめる。

## 読み方と限界

- 共起は融合の「手がかり」であって証明ではない。審査官が検索のために付けた分類や、一つの文書が複数の用途を述べただけの付与でも共起は起きる
- 分類の改訂や付与方針の変化で、共起の増減が見かけだけになることがある（classification-revision を参照）
- 分類コードを使う方法は、分類に現れない新しい概念（まだ分類が無い技術）を捉えにくい。本文の語から意味の近さを見る方法を併用する研究もある（二次的な紹介で、詳細は未検証）
- 件数の多い分類が上位に並ぶだけで、小さな分野の芽は埋もれやすい。補正と、小さな分野だけを抜き出した見直しを併用する

## 関連

分類の使い方は ipc・cpc を参照。共起の結果は patent-map にネットワークとして描ける。融合の兆しを使って未開拓の領域を探す方法は whitespace-analysis、時間の中での位置づけは technology-life-cycle と合わせて読む。
