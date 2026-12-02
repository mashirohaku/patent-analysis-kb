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
  - title: 'WIPO Patent Analytics Handbook（2022）第 6 章 Patent Citations'
    url: https://wipo-analytics.github.io/handbook/citations.html
    accessed: 2026-12-02
  - title: 'Alessandri, Cappelli, Cucculelli and Mondolo, Technological trajectories in the circular economy: Evidence from patent networks and patent portfolios, Environmental Innovation and Societal Transitions 59, 101091, 2025（要旨）'
    url: https://doi.org/10.1016/j.eist.2025.101091
    accessed: 2026-12-02
  - title: 'Rejeb, Rejeb, Zailani, Kayikci and Keogh, Examining Knowledge Diffusion in the Circular Economy Domain: a Main Path Analysis, Circular Economy and Sustainability 3(1), 125-166, 2022'
    url: https://doi.org/10.1007/s43615-022-00189-3
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-12-02
relations:
  requires: [citation-analysis]
  complements: [technology-life-cycle]
  validated_by: [hummon-doreian-1989]
method:
  questions: [どの特許が技術の発展の節目だったか, 技術はどこで枝分かれしどの系統が行き止まりになったか, 技術の担い手はいつ変わったか, 技術の発展の太い道は一本か複数か, 技術の最前線に届く出願人はどんな特許の蓄え方をしているか]
  input:
    required: [特許番号と各特許が引用する特許の番号の対応表]
    optional: [年・出願人・技術内容（経路の表に添えるため）, 引用の付け手（審査官か出願人か）, 主な出願人の特許の件数と分野の内訳（出願人の特徴と結びつけるとき）]
  output: [主経路となる特許の列, 年・出願人・技術内容を添えた主経路の表, 重みの大きい辺から広げた複数の主経路（key-route）を重ねた経路の図]
  suitable_for: [発展の節目の特許の発見, 技術動向調査で技術のつながりを示す, 研究開発の企画での分岐と行き止まりの確認, 複数の技術軌道の並び立ちの確認]
  unsuitable_for: [最も重要な特許の並びを示すこと, 経路に載らない特許の価値が低いと言うこと, 公開前の最新の動き]
  quality_checks: [引用の循環を取り除いたか, 母集団の切り方を変えても経路が保たれるか, 引用の多い国の特許に経路が偏っていないか, 主経路上の特許を読み節目の理由を確かめる, 引用をファミリー単位で数えたか, 審査官の引用と出願人の引用を区別したか]
  human_judgment: [母集団の切り方, 横断の重みの方式の選び方, 節目である理由の説明, 主経路を一本にするか複数にするか]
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

一本の道に絞ると、並び立つ技術の系統が落ちる。そこで、経路の選び方にいくつかの型がある。始点（または終点）から重みの最も大きい辺を一歩ずつ選んでたどる局所の主経路（前向き・後ろ向き）、重みの合計が最大になる道を選ぶ全体の主経路、重みの最も大きい辺を起点にして前と後ろへ広げる key-route の主経路である。key-route は、重みが 2 番目、3 番目の辺についても同じ手順を繰り返して道を重ねるので、複数の主経路を一度に示せる。Rejeb らはこの 3 つの型を整理し、横断の重みに SPC（Search Path Count）を使って、循環経済の論文の引用ネットワーク（Web of Science の 1970〜2020 年の 5,431 本）に当てはめた [S6]（特許ではなく論文の例）。特許に当てはめるときも、経路を何本重ねるかは人が決める。

世界知的所有権機関（WIPO）の特許分析ハンドブックは、引用の章で主経路分析を紹介している [S4]。起源を Hummon と Doreian の DNA 理論の研究に置き、特許への応用として Magee らの手順を挙げる。分類の重なりで対象分野の特許を集め、前後の引用で知識のネットワークを作り、知識が後まで受け継がれる度合い（知識の持続性）の高い特許を見つけ、そこから主経路をたどる、という流れである [S4]。

## 具体例

Verspagen は燃料電池の特許の引用ネットワークで主経路を求め、中心となる技術軌道と周辺の軌道を分けて示した。複数の道を重ねた「主経路のネットワーク」や、年ごとに区切って経路の変化を見る拡張も提案している [S2]（拡張の中身は二次的な紹介に基づく。未検証）。

（架空の例）電池の電極に関する母集団 3,000 件で主経路を求めると、14 件の列が得られる。2 件目はある材料メーカー、9 件目で大学の特許に切り替わり、以後は別の企業が続く。この切り替えが「技術の担い手が変わった時期」を示す手がかりになる。

WIPO のハンドブックは、Magee らの手順を太陽光発電（Park と Magee、2017 年）や CRISPR（Magee ら、2018 年）に当てはめた例を紹介している。CRISPR では 3 本の主経路と 6 つのクラスタが見つかったとしている [S4]。

Alessandri らは、循環経済（サーキュラーエコノミー）の特許の引用ネットワークに主経路分析を当てはめ、主要な技術軌道を取り出した。軌道を技術・地域・事業・環境政策の面から特徴づけたうえで、主な出願人の特許の蓄えの総数（技術の力の代わり）と、循環経済の下位分野への集中の度合い（専門化の代わり）を回帰分析で調べた。特許の蓄えが多いほど技術の最前線に届きやすく、専門化は最前線にとどまる力と結びつくが、行き過ぎると逆に働くと報告している [S5]（要旨による。使った主経路の型が key-route かどうかと件数は未検証）。主経路の結果を出願人の属性と結びつけると、「誰が最前線に残るか」という経営の問いに使える。

## 読み方と限界

- 主経路は「最も引用の流れが太い道」であって、「最も重要な特許の並び」ではない。経路に載らなかった特許が価値の低い特許とは限らない
- 引用は審査官が付けた分も含むため、出願人の意図だけでなく審査の慣行（国ごとの引用の付け方）に左右される。国をまたぐ母集団では、引用の多い国の特許に経路が偏りやすい
- 母集団の切り方で経路が変わる。主経路が半導体製造の技術軌道を反映しているかを検証した研究もあり、方式や母集団によって結果が異なる点が論じられている [S3]（内容は題名と要旨の範囲）
- 公開前の特許は引用されていないため、最新の部分は終点として扱われやすい
- 引用データそのものの癖も経路に効く。WIPO のハンドブックは、引用の件数がデータベースで違うこと、米国特許商標庁（USPTO）の引用の一覧は欧州特許庁より長くなりがちなこと、出願人が付けた引用は審査官の引用より請求項への影響が小さいことがあること、ファミリー単位で数え直すと件数が大きく減ることを挙げている [S4]
- Magee らの手順は米国特許分類に頼っており、その分類は 2015 年に使われなくなった。IPC・CPC だけで同じ頑健さが得られるかは分からないと、ハンドブックは注意している [S4]

## 関連

被引用数のような個々の特許の指標（forward-citations）と違い、ネットワーク全体の流れから経路を選ぶ。引用分析（citation-analysis）の応用の一つで、時間軸での段階を見る技術ライフサイクル分析（technology-life-cycle）と併用すると、節目の特許に年代の意味を付けられる。元になる論文は hummon-doreian-1989、引用をたどって母集団を広げる検索は citation-search を参照。
