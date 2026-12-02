---
id: gtm-technology-opportunity
title: '生成位相マッピング（GTM）による技術機会の探索'
title_en: 'Technology Opportunity Discovery with Generative Topographic Mapping'
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 事業開発, 経営戦略]
level: 応用
tags: [可視化, テキスト分析, 機械学習, 研究開発, 新規事業, 韓国]
origin: 'Yoon と Magee（2018）が GTM の空白のセルとリンク予測を組み合わせた。その後、Wang ほか（2022）が SAO と、Liu ほか（2023）が異分野からの発想の移し替えと、Jung ほか（2025）が企業の占有の予測と組み合わせた'
related: [whitespace-analysis, sao-analysis, text-mining, patent-map, technology-convergence, function-based-opportunity-discovery, rd-theme-selection, publication-lag]
sources:
  - title: 'Yoon, B. & Magee, C. L. (2018) Exploring technology opportunities by visualizing patent information based on generative topographic mapping and link prediction. Technological Forecasting and Social Change 132, 105-117'
    url: https://doi.org/10.1016/j.techfore.2018.01.019
    accessed: 2026-12-02
  - title: 'Wang, J. ほか (2022) Technology opportunity discovery based on patent analysis: a hybrid approach of subject-action-object and generative topographic mapping. Technology Analysis & Strategic Management 36(9)'
    url: https://doi.org/10.1080/09537325.2022.2126306
    accessed: 2026-12-02
  - title: 'Liu, Z., Feng, J. & Uden, L. (2023) From technology opportunities to ideas generation via cross-cutting patent analysis: Application of generative topographic mapping and link prediction. Technological Forecasting and Social Change 192, 122565'
    url: https://doi.org/10.1016/j.techfore.2023.122565
    accessed: 2026-12-02
  - title: 'Jung, J., Kim, S. & Yoon, B. (2025) A data-driven approach to establishing a patent strategy by generating a patent map based on generative topographic mapping. Technological Forecasting and Social Change 220, 124325'
    url: https://doi.org/10.1016/j.techfore.2025.124325
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [text-mining]
  complements: [sao-analysis, whitespace-analysis]
  limited_by: [publication-lag]
method:
  questions: [特許の地図の上で、まだ特許が無いがありうる技術の位置はどこか, 空白の位置はどんな語・技術要素の組み合わせを意味するか, どの空白が既存の技術とつながりやすく有望か, 競合各社が地図のどこを占め、これから占めそうか]
  input:
    required: [対象分野の特許の母集団, 各特許の語または SAO の構造から作った特許×語（トピック）の行列]
    optional: [出願人（企業ごとの占有を見るとき）, 参照する別分野の特許（異分野から発想を移すとき）, 特許分類（F ターム など）]
  output: [特許を 2 次元の格子に置いた地図, 空白のセルごとの推定の語のベクトル, リンク予測や類似度で順位を付けた空白の候補, 企業ごとの占有と予測の地図]
  suitable_for: [研究開発のテーマの候補出し, 空白の中身を語で説明したいホワイトスペース分析, 競合の占有から特許戦略の方向を考える]
  unsuitable_for: [空白が実現できる・需要があることの証明, 出願の推移が安定しない技術での空白の予測（効きが技術の型による）]
  quality_checks: [過去の時点で作った地図の空白が、その後に実際に埋まったかで当たりを確かめる, 格子の大きさや語の選び方を変えても候補が大きく変わらないか見る, 公開前の 18 か月の出願が空白に見えていないか]
  human_judgment: [母集団の範囲, 格子の大きさと語の選び方, 空白の語のベクトルを技術の案として読み解くこと, 候補の技術的な実現性と需要の判断]
---
# 生成位相マッピング（GTM）による技術機会の探索

## 概要

特許文献を語のベクトルにして 2 次元の格子の地図に置き、特許の無い格子（空白のセル）を「まだ無いがありうる技術」の候補として読む手法である。生成位相マッピング（GTM: Generative Topographic Mapping）は、高い次元のデータを低い次元の格子に写す確率的な次元圧縮の方法で、地図の各点から元の語の空間へ戻す写像を持つ（未検証）。この戻す写像のおかげで、空白のセルにも「その位置ならどんな語が並ぶか」という推定の語のベクトルを付けられる点が、ふつうのパテントマップとの違いである [S1]。

## 使う場面

- 研究開発のテーマを探すとき、空白の位置を語の組み合わせとして説明したい
- 空白が多すぎるとき、既存の技術とつながりやすい空白だけに絞りたい
- 競合各社の地図の上の占有を比べ、自社の特許戦略の方向を考えたい

## 進め方

要旨による手順を、4 本の論文から組み立てた。

1. 対象分野の母集団を集め、本文から語（技術の中核の概念や機能）を取り出して特許×語の行列を作る [S1]。語の代わりに主語・動作・目的語（SAO）の構造から技術の構成要素とトピックを取り出し、特許×トピックの行列にする派生もある [S2][S4]
2. GTM で特許を 2 次元の格子に置き、特許の無いセルを見つけて、各セルの推定の語のベクトルを出す [S1]
3. 空白を絞る。Yoon と Magee は、既存の技術のセルとつながりそうな空白をリンク予測で選んだ [S1]。Wang ほかは意味の類似度で新しさを測った [S2]
4. 異分野から発想を移す派生では、特許分類（F ターム）で対象の技術と参照する技術の関係を見つけ、対象の側の空白に、似た参照の側の発想をコサイン類似度とリンク予測で移す [S3]
5. 企業の占有を見る派生では、地図を K 平均法で小領域に分け、各企業の視点で技術の点を特徴づける。GTM に基づく分類のモデルで空白の点と企業の占有を予測し、他の指標と合わせて将来の戦略を点数にする [S4]
6. 過去の時点の地図で予測した空白が、その後に実際に開発されたかを比べて当たりを確かめる [S1]

## 具体例

Wang ほかは、炭層メタン（石炭層に含まれるメタン）の採取の技術に SAO と GTM を当てはめ、技術の細部が分かる機会の候補を出せたと報告した [S2]。Liu ほかは、天然ガスハイドレートと炭層メタンの採取の技術の間で、片方の空白にもう片方の発想を移した [S3]。Jung ほかは自動運転の産業で、企業ごとの特許戦略の型を地図の上に描いた [S4]。

## 読み方と限界

- Yoon と Magee は 3 つの技術で試し、出願の推移が安定した技術ではよく当たったが、手法の効きは技術の型（伸びる・安定・衰える）によると述べている [S1]
- 同じ論文では、意味の類似度によるリンク予測が機械学習の予測より良かった。学習データが少なかったためと説明されている [S1]
- 空白は技術の案であって、実現できることや需要があることの証拠ではない。ホワイトスペース分析と同じく、空白の理由を特許以外の情報で確かめる
- 公開前の 18 か月の出願は地図に載らないので、直近の領域が空白に見える（publication-lag）
- 格子の大きさや語の選び方で空白の位置が変わる。論文ごとの具体的な設定値は要旨に無く、確かめていない（未検証）

## 関連

空白を件数の表で探す基本形は whitespace-analysis、SAO の抽出は sao-analysis、語の取り出しは text-mining を参照。機能の似かよりから用途を探す方法は function-based-opportunity-discovery、分類の共起から融合を探す方法は technology-convergence にある。
