---
id: date-basis-selection
title: 集計に使う日付の選び方：出願日・優先日・公開日
title_en: Choosing the Reference Date for Patent Counts
type: 分析手法
stage: [前処理, 分析]
purpose: [経営戦略, 研究開発, 政策, 知財実務]
level: 入門
tags: [データ整備, 出願動向, 統計]
origin: 特許統計の数え方の約束事。WIPO のオープンソース特許分析の手引き（マニュアル第 2 版・ハンドブック）が整理
related: [publication-lag, filing-trend, family-aggregation, application-vs-grant, growth-rate, oecd-patent-statistics-manual]
sources:
  - title: WIPO Patent Analytics Handbook, Chapter 4 Counting Patent Data
    url: https://wipo-analytics.github.io/handbook/patents.html
    accessed: 2026-11-30
  - title: WIPO Manual on Open Source Patent Analytics (2nd edition), Chapter 5 Datafields
    url: https://wipo-analytics.github.io/manual/datafields.html
    accessed: 2026-11-30
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-30
relations:
  precedes: [filing-trend, growth-rate]
  complements: [family-aggregation]
  limited_by: [publication-lag, application-vs-grant]
method:
  questions: [年ごとに数えるとき、どの日付で年を決めるか, 研究開発の時期に近いのはどの日付か, 直近の何年分を切るか]
  input:
    required: [公報ごとの最先の優先日・出願日・公開日]
    optional: [登録日, 種別コード, ファミリーの識別子]
  output: [選んだ日付の基準と理由の記録, 基準ごとの年次件数の比較, 欠けている年の範囲の注記]
  suitable_for: [年次推移や伸び率の前の基準の統一, 研究開発の時期の推定, 特許庁の業務量や権利の数を見る目的の区別]
  unsuitable_for: [直近 2〜3 年の動きを件数で言い切ること, 基準の違う集計どうしをそのまま並べること]
  quality_checks: [最先の優先日を日付の並べ替えで取ったか, 日付が空欄や不正な値の件を数えたか, 基準を変えたときに年次の形がどれだけ動くか見たか, 図に基準の日付と切った年を書いたか]
  human_judgment: [目的に合う日付の基準, 直近の何年分を参考値にするか]
---
# 集計に使う日付の選び方：出願日・優先日・公開日

## 概要

特許 1 件には、最初に出した日（優先日）、その国に出した日（出願日）、公開された日、登録された日という複数の日付がある。年ごとに数えるとき、どれで年を決めるかで推移の形が変わる。この手法は、目的に合う日付を選び、その理由と欠ける期間を集計の前に決めておく前処理である。

## 使う場面

- 年次推移や伸び率を出す前に、基準を揃えたいとき
- 研究開発がいつ行われたかを推し量りたいとき
- 特許庁の業務量や、成立した権利の数を見たいとき（この場合は別の日付を使う）

## 進め方

1. 目的を確かめる。研究開発や技術の動きを見るなら最先の優先日を使う。WIPO の手引きは、優先日が研究開発への投資の時期に最も近いとして、経済的な分析に最も重要な日付と位置づけている [S1][S2]。
2. 最先の優先日を取り出す。1 件が複数の優先権を持つことがあり、データベースは一覧の順を揃えていないため、日付で並べて最も早いものを取る [S1]。
3. 優先日が取れない件の扱いを決める。公開日は最も手に入りやすく、推移を描くのに唯一使える日付であることも多いが、元の活動から 2〜3 年遅れた形を映す [S2]。
4. 権利の数を見るなら登録日、特許庁の受付の量を見るなら出願日、と目的で分ける。
5. 直近の欠ける期間を決める。公開は出願から 18 か月〜2 年以上遅れるため、手引きは直近 2〜3 年を切り、その理由を書くよう勧めている [S1]。
6. 日付が空欄、または「0001-01-01」のような不正な値の件を数え、除くか直すかを記録する [S1]。

## 具体例

WIPO の手引きの例では、国際出願の出願日が優先日の 12 か月後になっている [S2]。同じ発明でも、優先日で数えれば前の年、出願日で数えれば次の年に入ることが多い。手引きはさらに、ドローンの母集団で 1 件の米国出願が 146 件の優先権を挙げ、最も早いものは 2007 年 12 月、最も遅いものは 2017 年だった例を示している [S1]。先頭の優先権をそのまま使うと、年が 10 年近くずれることがある。

（架空の例）同じ母集団を公開日で数えると 2022 年が山、優先日で数えると 2020 年が山になった。2 年のずれは公開までの時間差で説明でき、技術の山は 2020 年ごろと読むのがよい。

## 読み方と限界

- 優先日の基準は研究開発の時期に近い一方、直近ほど件数が欠ける。公開日の基準は欠けにくいが、動きが遅れて見える [S2]。どちらにも弱みがあり、図に基準を書くことで読み違いを防ぐ。
- 出願の件数と登録の件数を同じ日付で並べると、出願と権利の取り違え（application-vs-grant）になりやすい。
- 基準の違う集計（ある報告は優先日、別の報告は出願日）を並べて比べない。

## 関連

直近の欠けそのものは publication-lag、日付を決めたあとの推移は filing-trend と growth-rate で扱う。ファミリーに集約するときの代表の日付は family-aggregation と合わせて決める。数え方の公的な手引きとして oecd-patent-statistics-manual もある。
