---
id: main-path-analysis
title: 主経路分析
title_en: Main Path Analysis
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 政策]
level: 応用
tags: [引用, 可視化, 研究開発, 統計]
origin: Hummon と Doreian（1989、引用ネットワークの主経路）。特許への適用は Verspagen（2007）など
related: [citation-analysis, hummon-doreian-1989, forward-citations, technology-life-cycle, citation-search]
sources:
  - title: Batagelj, Efficient Algorithms for Citation Network Analysis（arXiv:cs/0309023）
    url: https://arxiv.org/abs/cs/0309023
    accessed: 2026-11-29
  - title: Verspagen, Mapping Technological Trajectories as Patent Citation Networks（Eindhoven University of Technology 研究ポータルの書誌）
    url: https://research.tue.nl/en/publications/mapping-technological-trajectories-as-patent-citation-networks-a--2/
    accessed: 2026-11-29
  - title: Do main paths reflect technological trajectories?（Scientometrics 2021）
    url: https://link.springer.com/article/10.1007/s11192-021-04023-9
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  requires: [citation-analysis]
  complements: [technology-life-cycle]
  validated_by: [hummon-doreian-1989]
method:
  questions: [どの特許が技術の発展の節目だったか, 技術はどこで枝分かれしどの系統が行き止まりになったか, 技術の担い手はいつ変わったか]
  input:
    required: [特許番号と各特許が引用する特許の番号の対応表]
    optional: [年・出願人・技術内容（経路の表に添えるため）]
  output: [主経路となる特許の列, 年・出願人・技術内容を添えた主経路の表]
  suitable_for: [発展の節目の特許の発見, 技術動向調査で技術のつながりを示す, 研究開発の企画での分岐と行き止まりの確認]
  unsuitable_for: [最も重要な特許の並びを示すこと, 経路に載らない特許の価値が低いと言うこと, 公開前の最新の動き]
  quality_checks: [引用の循環を取り除いたか, 母集団の切り方を変えても経路が保たれるか, 引用の多い国の特許に経路が偏っていないか, 主経路上の特許を読み節目の理由を確かめる]
  human_judgment: [母集団の切り方, 横断の重みの方式の選び方, 節目である理由の説明]
---
# 主経路分析

## 概要

特許どうしの引用関係を「古い特許から新しい特許へ知識が流れる有向のネットワーク」と見なし、その中で最も多くの知識の流れが通る一本の道（主経路）を取り出す手法である。技術がどの特許を踏み石にして発展してきたかを、件数ではなく流れの構造から示せる。もとは学術論文の引用ネットワークで DNA 理論の発展をたどるために考案され、のちに特許へ応用された [S1]。Verspagen は特許の引用ネットワークの主経路を技術軌道（技術が進む典型的な道筋）として描く使い方を示し、燃料電池を例にした [S2]。

## 使う場面

- ある技術分野で、どの特許が発展の節目だったかを短時間で見つけたいとき
- 技術動向調査で、年別の件数では見えない「技術のつながり」を示したいとき
- 研究開発の企画で、技術が枝分かれした地点（分岐）や、行き止まりになった系統を確認したいとき

## 進め方

1. 対象技術の母集団を作る。入力は特許番号と、各特許が引用する特許の番号の対応表（引用データ）
2. 母集団の内側の引用だけで有向グラフを作る。引用する側から引用される側へ辺をつなぐ。引用が循環していると計算できないので、循環を取り除く（Batagelj も引用ネットワークの非巡回性を論点にしている [S1]）
3. 各辺に「横断の重み」を付ける。始点（誰も引用しない最古の特許）から終点（まだ誰からも引用されない最新の特許）までのすべての道のうち、その辺を通る道の数を数えるのが基本で、数え方に複数の方式がある。Hummon と Doreian が示した SPLC・SPNP と呼ばれる重みは、Batagelj が辺の数に比例する時間で計算できる方法を示した [S1]
4. 重みの大きい辺をたどり、始点から終点までの道を選ぶ。出力は一本の特許の列（主経路）で、年・出願人・技術内容を添えて表にする
5. 主経路上の特許の請求項や明細書を読み、なぜ節目なのかを説明する

## 具体例

Verspagen は燃料電池の特許の引用ネットワークで主経路を求め、中心となる技術軌道と周辺の軌道を分けて示した。複数の道を重ねた「主経路のネットワーク」や、年ごとに区切って経路の変化を見る拡張も提案している [S2]（拡張の中身は二次的な紹介に基づく。未検証）。

（架空の例）電池の電極に関する母集団 3,000 件で主経路を求めると、14 件の列が得られる。2 件目はある材料メーカー、9 件目で大学の特許に切り替わり、以後は別の企業が続く。この切り替えが「技術の担い手が変わった時期」を示す手がかりになる。

## 読み方と限界

- 主経路は「最も引用の流れが太い道」であって、「最も重要な特許の並び」ではない。経路に載らなかった特許が価値の低い特許とは限らない
- 引用は審査官が付けた分も含むため、出願人の意図だけでなく審査の慣行（国ごとの引用の付け方）に左右される。国をまたぐ母集団では、引用の多い国の特許に経路が偏りやすい
- 母集団の切り方で経路が変わる。主経路が半導体製造の技術軌道を反映しているかを検証した研究もあり、方式や母集団によって結果が異なる点が論じられている [S3]（内容は題名と要旨の範囲）
- 公開前の特許は引用されていないため、最新の部分は終点として扱われやすい

## 関連

被引用数のような個々の特許の指標（forward-citations）と違い、ネットワーク全体の流れから経路を選ぶ。引用分析（citation-analysis）の応用の一つで、時間軸での段階を見る技術ライフサイクル分析（technology-life-cycle）と併用すると、節目の特許に年代の意味を付けられる。元になる論文は hummon-doreian-1989、引用をたどって母集団を広げる検索は citation-search を参照。
