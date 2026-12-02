---
id: patent-portfolio-value-analysis
title: 'ポートフォリオの価値評価（書誌の指標と管理者の評価の組み合わせ）'
title_en: 'Patent Portfolio Value Analysis'
type: 分析手法
stage: [分析, 解釈, 報告・活用]
purpose: [経営戦略, 研究開発, 知財実務, 投資・提携]
level: 実務
tags: [価値評価, 経営判断, 引用, 権利情報, 欧州]
origin: 'Grimaldi・Cricelli・Di Giovanni・Rogo（2015、Technological Forecasting and Social Change）'
related: [claim-count, forward-citations, family-size, portfolio-analysis, patent-asset-index, quantitative-qualitative, licensing-opportunity, ma-due-diligence]
sources:
  - title: 'Grimaldi, M., Cricelli, L., Di Giovanni, M. & Rogo, F. (2015) "The patent portfolio value analysis: A new framework to leverage patent information for strategic technology planning", Technological Forecasting and Social Change 94, 286-302'
    url: https://doi.org/10.1016/j.techfore.2014.10.013
    accessed: 2026-12-02
  - title: 'Grimaldi, M., Cricelli, L. & Rogo, F. (2018) "Valuating and analyzing the patent portfolio: the patent portfolio value index", European Journal of Innovation Management 21(2), 174-205'
    url: https://doi.org/10.1108/EJIM-02-2017-0009
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [claim-count, forward-citations, family-size]
  complements: [portfolio-analysis]
method:
  questions: [自社のどの特許を強め、どれをライセンスに出し、どれを手放すか, 特許ポートフォリオは技術とイノベーションの戦略に沿っているか]
  input:
    required: [自社の特許の一覧, 特許ごとの請求項の数・被引用数・市場の広さ（出願国）, 管理者による戦略上の重要さと経済上の重要さの評価]
    optional: [特許と事業・製品の対応, 維持の費用]
  output: [特許ごとの総合の評価値, 強める・ライセンス・放棄の検討・売却の振り分け, 事業の中核との合い方の一覧]
  suitable_for: [自社のポートフォリオの棚卸し, 維持・放棄・ライセンスの判断の下ごしらえ, 技術の計画と特許の管理のすり合わせ]
  unsuitable_for: [他社のポートフォリオの評価（管理者の評価が取れない）, 金額での価値の算定, 企業どうしの順位付け]
  quality_checks: [管理者の評価の基準が評価者の間でそろっているか, 書誌の指標を年と分野でそろえたか, 評価の高低が特定の事業部に偏っていないか]
  human_judgment: [戦略上・経済上の重要さの採点, 書誌の指標と管理者の評価の重みづけ, 振り分けの結果をどう実行するか]
---
# ポートフォリオの価値評価（書誌の指標と管理者の評価の組み合わせ）

## 概要

自社の特許ポートフォリオの価値を、特許データベースから取れる書誌の指標と、社内の管理者による戦略・経済の評価を組み合わせて測る手法。Grimaldi らが 2015 年に、技術の計画に特許情報を生かす枠組みとして発表した [S1]。数字だけ、または人の判断だけで決めず、両方を並べて「この特許をどうするか」を決める材料にする。

## 使う場面

特許の数が多くなり、維持の費用に見合うかを見直したいとき、事業と技術の戦略に特許の管理を合わせたいときに使う。著者らはイタリアの航空宇宙・防衛の大手 Finmeccanica（現在の Leonardo）に所属する 2 人を含み、この業界の 2 社で枠組みを実際に回した [S1]（要旨による）。

## 進め方

1. 対象の特許の一覧を作り、データベースから価値を決める要素として請求項の数・被引用数・市場の広さ（どの国で守られているか）を取る [S1]
2. 管理者に面談し、特許ごとに戦略上の重要さと経済上の重要さを評価してもらう [S1]
3. 書誌の指標と管理者の評価をまとめて特許ごとの評価を出す。続く論文では、これらを多基準の方法で 1 つの指数（特許ポートフォリオ価値指数、PPVI）にまとめている [S2]
4. 評価を事業の中核と照らし、強める・ライセンスに出す・手放すことを検討する・売る、のどれに当たるかを振り分ける [S2]
5. 結果を技術とイノベーションの戦略と突き合わせ、計画に反映する [S1]

2015 年の論文で書誌の指標と管理者の評価をどう組み合わせたか（行列にしたか、重みを付けたか）は要旨に書かれておらず、確かめていない（未検証）。

## 具体例

続く論文では、イタリアの航空宇宙・防衛の会社が持つ 3,532 件の特許文献にこの指数を当てはめた [S2]（要旨による）。定性の整理と合わせて読むと、各特許が事業の中核とどれだけ合っているかが分かり、強化・ライセンス・放棄の検討・売却の判断の手がかりになったと報告されている [S2]。

（架空の例）ある部品メーカーの特許 400 件で、被引用が多く 10 か国以上で守られているのに、管理者が「今の事業では使っていない」と評価した特許群が見つかった。書誌の上では強く、社内では使っていないので、ライセンスや売却の候補として検討に回す。逆に被引用は少ないが主力製品を守る特許は、書誌の指標が低くても維持する。

## 読み方と限界

管理者の評価が入るので、自社の特許にしか使えない。他社のポートフォリオを外から評価する場面では、書誌の指標だけの方法（パテント・アセット・インデックスなど）になる。管理者の評価は人によって基準がずれやすく、採点の基準を先に文書にしておかないと、部門の声の大きさが結果に出る。

書誌の指標には、被引用数の打ち切り（新しい特許ほど少ない）や分野による差が乗る。年と分野でそろえずに足し合わせると、古い特許や引用の多い分野の特許が高く出る。評価値は社内での相対の順位であり、売買の金額やライセンス料を示すものではない。

## 関連

使う書誌の指標は請求項の数（claim-count）・被引用数（forward-citations）・ファミリーサイズ（family-size）。図にするときはポートフォリオ分析・バブルチャート（portfolio-analysis）と組み合わせる。定量と定性を並べる考え方は定量分析と定性分析の組み合わせ（quantitative-qualitative）。振り分けた結果はライセンス機会の探索（licensing-opportunity）や M&A・投資の知財デューデリジェンス（ma-due-diligence）につながる。
