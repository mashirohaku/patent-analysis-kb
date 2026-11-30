---
id: claim-count
title: 請求項の数
title_en: Number of Claims
type: 指標
stage: [分析, 解釈]
purpose: [知財実務, 経営戦略, 投資・提携]
level: 入門
tags: [価値評価, 権利情報, 統計]
origin: Tong と Davidson（1994）、Lanjouw と Schankerman（2001・2004）が価値の代理として利用。OECD が 2013 年に計算手順を整理
related: [patent-scope, family-size, backward-citations, forward-citations, count-is-not-value, country-filing-differences, oecd-patent-quality-indicators]
sources:
  - title: OECD, Measuring Patent Quality - Indicators of Technological and Economic Value（Squicciarini ほか, 2013）
    url: https://www.oecd.org/en/publications/measuring-patent-quality_5k4522wkw1r8-en.html
    accessed: 2026-11-29
  - title: OECD, Measuring Patent Quality（同 PDF 全文。請求項の指標は 30〜34 ページ）
    url: https://www.oecd.org/content/dam/oecd/en/publications/reports/2013/06/measuring-patent-quality_g17a22f5/5k4522wkw1r8-en.pdf
    accessed: 2026-11-29
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-29
relations:
  alternative_to: [patent-scope]
  complements: [family-size, forward-citations, backward-citations]
  limited_by: [count-is-not-value, country-filing-differences]
  validated_by: [oecd-patent-quality-indicators]
method:
  questions: [出願人がその特許をどれだけ重く見ているか, 守りたい技術の側面がどれだけ多いか]
  input:
    required: [特許ごとの請求項の本数]
    optional: [後方引用数, 出願年と技術分野, 登録済みか審査中かの別]
  output: [1 件あたりの請求項の数, 後方引用数で割った補正済みの値, 同じ年・分野の最大値で割った 0〜1 の値]
  suitable_for: [価値の代理の一つとして合成指標に入れる, 同じ分野・同じ出願年の中での比較]
  unsuitable_for: [権利範囲の広さの判断, 庁をまたいだ比較や古い特許との比較]
  quality_checks: [登録時か公開時か、使う本数の時点を揃える, 制度や料金の変わり目をまたいでいないか確かめる, 審査中の出願が多い群は平均が高めに出ると見る]
  human_judgment: [重要な特許は独立請求項を読んで実際の広さを確かめる]
---
# 請求項の数

## 定義

1 件の特許（出願）に含まれる請求項の本数である。請求項は、特許権者が独占できる範囲の境界を文章で定めたものなので、数と内容が権利の広さを左右する [S1]。単純な本数のほか、後方引用数（審査で挙げられた先行文献の数）で割った「補正済み」の形も使われる。これは、先行文献が多い特許は属する技術分野が成熟していて権利の範囲が比較的はっきりしているため、請求項の多さの意味が変わる、という Lanjouw と Schankerman の考えにならったものである [S2]。

## 何が分かるか

請求項が多いほど、守りたい技術の側面が多く、期待される価値も高いとみなされてきた（Tong と Davidson 1994、Lanjouw と Schankerman 2001・2004）[S2]。特許料が請求項の数に応じて決まる制度が多いため、追加費用を払ってでも請求項を増やすのは、その特許を重く見ている印と読める [S2]。OECD は、被引用数・ファミリーサイズ・世代的な一般性などとともに、請求項の数を特許の質の合成指標の部品にしている [S1]。

## 計算のしかた

必要なのは、特許ごとの請求項の本数だけである。OECD の手順では、欧州特許庁（EPO）の公報情報から、登録された特許は登録時の本数、まだ審査中のものは公開時の本数を使う [S2]。同じ出願年・同じ技術分野の最大値で割って 0〜1 に揃えると、年や分野をまたいで比べやすい。日本・米国・欧州の公報データでも、請求項の本数は公報本文から数えられる。

## 具体例

OECD の集計では、EPO のバイオ技術の特許は 1 件あたりの請求項が平均 22 本（1999 年）から 13 本（2009 年）に減っており、標準偏差も 16 超から 12 に縮んだ。微細・ナノ技術の特許も 20 本から 12 本に減った [S2]。（架空の例）2009 年の A 社の特許の平均が 14 本で、1999 年の B 社の平均が 22 本でも、B 社の方が強いとは言えない。年代で請求項の書き方の水準が変わっているためである。

## 注意点

- 制度の違い: 日本では 1975 年まで 1 出願 1 請求項の原則（一出願一請求項）が続いたため、日本特許庁の出願は他庁より請求項が少なめに出る。EPO では 2008 年 4 月 1 日の前後で超過料金が「11 本目から 45 ユーロ」から「16 本目から 200 ユーロ」に変わり、本数の分布が動いた [S2]。庁をまたいだ比較や古い特許との比較は避ける。
- 審査中の変動: 審査で請求項が削られたり変わったりするため、まだ審査中の新しい出願群では平均が高めに出る [S2]。
- 本数は広さではない: 従属請求項を細かく並べれば本数は増えるが、権利範囲の中心である独立請求項は広がらない。本数が多い特許でも、実際に効く請求項は 1 本かもしれない。重要な特許は請求項を読んで確かめる。
- 分野で水準が違う: 同じ分野・同じ出願年のグループ内で比べる。

## 関連

権利範囲を別の方法で見る patent-scope（分類の数）、地理的な広さの family-size、価値の代理として併用される forward-citations と backward-citations を参照。本数や件数を価値と同一視する誤りは count-is-not-value、庁ごとの書式の違いは country-filing-differences にまとめている。
