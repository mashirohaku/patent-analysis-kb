---
id: generality-originality
title: 一般性指数と独創性指数
title_en: Generality Index and Originality Index
type: 指標
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 政策]
level: 応用
tags: [引用, 価値評価, 特許分類, 統計]
origin: Trajtenberg・Henderson・Jaffe（1997）。Hall・Jaffe・Trajtenberg（2001）が整理。OECD（2013）が計算手順を公開
related: [forward-citations, backward-citations, citation-analysis, patent-scope, technology-convergence, hall-jaffe-trajtenberg-2001, oecd-patent-quality-indicators]
sources:
  - title: OECD, Measuring Patent Quality - Indicators of Technological and Economic Value（Squicciarini ほか, 2013）
    url: https://www.oecd.org/en/publications/measuring-patent-quality_5k4522wkw1r8-en.html
    accessed: 2026-11-29
  - title: OECD, Measuring Patent Quality（同 PDF 全文。一般性は 45〜48 ページ、独創性は 49〜52 ページ）
    url: https://www.oecd.org/content/dam/oecd/en/publications/reports/2013/06/measuring-patent-quality_g17a22f5/5k4522wkw1r8-en.pdf
    accessed: 2026-11-29
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-29
relations:
  requires: [forward-citations, backward-citations]
  validated_by: [hall-jaffe-trajtenberg-2001, oecd-patent-quality-indicators]
method:
  questions: [自分の分野の外にも役立った汎用的な技術か, 多様な分野の知識を組み合わせて生まれた特許か]
  input:
    required: [被引用の一覧と引用してきた特許の分類コード（一般性）, 引用した先行特許の一覧とその分類コード（独創性）]
  output: [一般性指数（0〜1。1 に近いほど散らばりが大きい）, 独創性指数（0〜1。同じ読み方）, 同じ分類の細かさ・同じ時期の中での比べ]
  suitable_for: [汎用技術の候補を見つける, 多様な知識を組み合わせた特許を見つける]
  unsuitable_for: [近い分野と遠い分野の区別, 最近の特許の一般性の評価, 国・庁をまたいだ比較]
  quality_checks: [引用の数が少ない特許は値が小さめに偏ると見る, 比べる対象の分類の細かさを揃える, 被引用を数える期間を揃える]
  human_judgment: [使う分類の階層（細かさ）の選び方, 散らばった先が近い分類か遠い分類かの読み]
---
# 一般性指数と独創性指数

## 定義

どちらも「技術分類の散らばり」を 1 から集中度を引いた形で表す 0〜1 の指標である。集中度には、市場の寡占度を測るハーフィンダール・ハーシュマン指数（HHI）と同じ、シェアの 2 乗和を使う [S1]。

- 一般性指数: ある特許を引用した後続の特許が、どれだけ幅広い技術分類にまたがるか。式は「1 − 引用してきた特許の分類シェアの 2 乗和」。被引用（前方引用）を使う。
- 独創性指数: ある特許が引用した先行特許が、どれだけ幅広い技術分類にまたがるか。同じ式だが、引用した側（後方引用）を使う。

提案は Trajtenberg らの 1997 年の研究で、OECD の整理は Hall らの 2001 年の定義を土台にしている [S1]。

## 何が分かるか

一般性が高い特許は、自分の分野の外にも役立った技術、つまり汎用的な技術の可能性を示す。研究では、汎用技術の特定、大学の技術が商業技術に与える役割、特許プールへの参加などの分析に使われている [S1]。独創性が高い特許は、多様な分野の知識を組み合わせて生まれた可能性を示す。ベンチャー企業の創出、欧州特許庁での審査の長さと結果、合併後の特許の価値などの分析に使われている [S1]。値が 1 に近いほど散らばりが大きい。

## 計算のしかた

一般性には「注目する特許の被引用の一覧」と、引用してきた各特許の分類コードが要る。独創性には「引用した先行特許の一覧」と、その分類コードが要る。OECD の版は、5 年以内の被引用を数え、4 桁（サブクラス）と、より細かい階層の分類をあわせて使い、分類の付与数でシェアを求める [S1]。独創性は 8 桁の細かさで計算している [S1]。必要なデータは、特許番号どうしの引用関係と分類コードで、公的な特許データベースの一括データから取れる。

## 具体例

（架空の例）特許 X を引用した後続特許が 10 件あり、そのすべてが同じ分類（H01M）に属するなら、シェアは 100% で 2 乗和は 1、一般性は 1 − 1 = 0 になる。後続 10 件が 5 つの分類に 2 件ずつ分かれるなら、2 乗和は 5 × 0.2² = 0.2、一般性は 0.8 になる。

OECD の集計では、EPO 出願の平均の独創性は 1990〜2009 年を通じて 0.6〜0.7 付近で安定していた。一般性は同じ期間に平均 0.4 付近から約 0.25 へ下がった [S1]。後者は、直近の特許ほど被引用が少なく測れないという事情の影響が大きいとみられる。

## 注意点

- 少数バイアス: 引用の数が少ないと、指数は小さめに偏る（Hall らが指摘）。OECD の版は、引用する特許に付く分類コードをすべて数えることで、この偏りを小さくしている [S1]。ただし完全には消えない。被引用が 1 件だけなら、その特許の分類が 1 つだけである限り一般性は 0 になる。
- 分類の細かさに依存: 分類を細かくするほど値は高くなる。4 桁と 7 桁で比べると、値の分布も大きく変わる [S1]。比べる対象は同じ細かさに揃える。
- 近い分野と遠い分野を区別しない: 技術的に近い別の分類も、完全に離れた分類も、同じ「別の分類」として数える [S1]。
- 打ち切り: 一般性は被引用が溜まるまで待つ必要があり、最近の特許は測れない。独創性は出願直後から測れる [S1]。
- 引用の付け方は庁や審査官で違う。国・庁をまたぐ比較はしない。

## 関連

素材になる引用の指標は forward-citations と backward-citations、引用の分析全般は citation-analysis にある。分類の数で広さを測る patent-scope、分類の掛け合わせを見る technology-convergence も併せて読むとよい。計算方法の出典は oecd-patent-quality-indicators と hall-jaffe-trajtenberg-2001 を参照。
