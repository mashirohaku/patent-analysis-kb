---
id: cd-index
title: CD 指数（引用による破壊性の指標）
title_en: CD Index (Consolidation-Disruption Index)
type: 指標
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 政策]
level: 応用
tags: [引用, 価値評価, 統計, 研究開発, 米国]
origin: Funk・Owen-Smith（2017, Management Science）。Park・Leahey・Funk（2023, Nature）が論文と特許に広く当てはめた
related: [citation-analysis, forward-citations, backward-citations, text-based-novelty, radicalness, breakthrough-prediction, main-path-analysis, patentsview]
sources:
  - title: Funk, Owen-Smith, A dynamic network measure of technological change, Management Science（2017。オンライン公開は 2016）
    url: https://doi.org/10.1287/mnsc.2015.2366
    accessed: 2026-12-02
  - title: Macher, Rutzer, Weder, Is there a secular decline in disruptive patents? Correcting for measurement bias, Research Policy 53(5), 104992（2024。arXiv 版）
    url: https://arxiv.org/abs/2306.10774v2
    accessed: 2026-12-02
  - title: Yang, Text vs. citations - A comparative analysis of breakthrough and disruption metrics in patent innovation, Research Policy 54(8)（2025）
    url: https://doi.org/10.1016/j.respol.2025.105295
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations:
  requires: [citation-analysis, forward-citations, backward-citations]
  complements: [text-based-novelty]
method:
  questions: [この特許は先行技術を置き換えたのか、強めたのか, 後の発明者は先行技術ではなくこの特許を土台にしたか]
  input:
    required: [注目する特許の後方引用（先行特許の一覧）, 注目する特許と先行特許を引用した後の特許の一覧と出願の年]
    optional: [技術分野, 出願の年]
  output: [特許ごとの CD 指数（-1〜1。1 に近いほど破壊的、-1 に近いほど強化）, 分野・年ごとの平均の推移]
  suitable_for: [影響の大きい特許が先行技術を置き換えたか強めたかを分ける, 被引用数だけでは見えない影響の質を見る]
  unsuitable_for: [影響の大きさそのものの評価, 後方引用の欠けたデータでの年をまたいだ比較, 出願したばかりの特許の評価]
  quality_checks: [後方引用のデータの開始年で値が変わっていないか確かめる, 窓の年数を揃えて比べる, 被引用数と併せて影響の大きさを確かめる]
  human_judgment: [窓の年数の選び方, 破壊的という結果を事業の意味でどう読むか]
---
# CD 指数（引用による破壊性の指標）

## 定義

ある特許のあとに出た特許が、その特許だけを引用するのか、その特許の先行特許も一緒に引用するのかを見て、先行技術を置き換えたか（破壊）、強めたか（強化）を測る指標である。Funk と Owen-Smith は、新しい発明が、それの土台になった知識への注目をどれだけ動かすかで技術の変化を測る考え方を示した [S1]。

Park ら（2023）の定式では、注目する特許より後の特許 i それぞれについて、注目する特許を t 年以内に引用していれば f = 1、注目する特許の先行特許を t 年以内に引用していれば b = 1 とし、次の平均を取る [S2]。

CD_t = (1/N) × Σ (−2 × f × b + f)

N は、注目する特許だけを引用した特許・注目する特許と先行特許の両方を引用した特許・先行特許だけを引用した特許の合計である。値は −1〜1 で、1 に近いほど破壊的、−1 に近いほど強化的になる。出願後 5 年の窓で数えたものを CD5 と呼ぶ [S2]。

## 何が分かるか

注目する特許だけを引用する後の特許が多いほど値は高く、後の発明者が先行技術を飛ばしてこの特許から始めた、つまり古い流れを置き換えたと読める。先行特許と一緒に引用されることが多ければ値は低く、既存の流れの上に積んだ改良と読める。Funk らは大学の発明に当てはめ、連邦政府の研究資金は流れを崩す発明につながり、企業との深い商業上の結びつきは現状を強める技術につながるとした [S1]。

Yang（2025）は、1980〜2017 年に米国特許庁へ出願された 600 万件を超える特許で、CD 指数とテキストに基づく指標（過去の特許と似ておらず将来の特許と似ている発明を高く評価する指数）を比べた。要旨によれば、両者は強く相関するが振る舞いは違う。テキストの指数は景気とともに上下し、CD 指数は長く下がり続けた。将来の被引用との関係は、テキストの指数が正、CD 指数が U 字型だった。小さく地理的に散らばったチームはテキストの指数が高く CD 指数は低い。著者は 2 つを補い合うものとしている [S3]。

## 計算のしかた

要るのは、注目する特許の後方引用（先行特許の一覧）と、注目する特許または先行特許を引用した後の特許の一覧・出願の年である。米国特許なら公的な一括データ（PatentsView など）の引用表から作れる。Park らの特許の分析は 1980〜2010 年の米国の登録特許 3,046,672 件と後方引用 29,777,375 件を使った [S2]。

## 具体例

（架空の例）特許 X の出願後 5 年に、X だけを引用した特許が 6 件、X と X の先行特許の両方を引用した特許が 2 件、X の先行特許だけを引用した特許が 12 件あったとする。合計 N は 20、和は 6 × 1 + 2 × (−1) + 12 × 0 = 4 で、CD5 = 4 / 20 = 0.2。やや破壊的と読める。両方を引用した特許が 6 件、X だけが 2 件なら −0.2 で、強化の側になる。

## 注意点

- 後方引用のデータの開始年に強く左右される。Park らは特許の破壊性が長く下がったと報告したが、Macher らは、その低下の 88% は 1976 年より前の後方引用をすべて切り捨てたことで説明できるとした。この偏りは技術分野ごとに違う。米国の法改正で出願への引用も認められたことを考え、期間を 2016 年まで延ばすと、1980 年以降、特に 2008 年以降に強く破壊的な特許は増えていた [S2]。年をまたいで比べるときは、引用のデータが古い年まで揃っているかを先に確かめる。
- 窓の年数を揃えないと比べられない。出願したばかりの特許は値が定まらない。
- 引用は審査官が付けたものを含む。破壊的という値は、市場で既存の製品を置き換えたことの証明ではない。
- 値は影響の向きを表し、大きさは表さない。被引用数と併せて読む。

## 関連

素材の引用は citation-analysis・forward-citations・backward-citations。テキストで新しさと影響を測る text-based-novelty とは補い合う関係にある [S3]。引用先の分野の違いを見る radicalness、影響の大きい特許を早く見つける breakthrough-prediction、発展の幹線を描く main-path-analysis と併せて読む。
