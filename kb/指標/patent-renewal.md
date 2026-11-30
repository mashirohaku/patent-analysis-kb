---
id: patent-renewal
title: '権利維持年数と維持率'
title_en: 'Patent Renewal / Patent Lifetime'
type: 指標
stage: [分析, 解釈]
purpose: [経営戦略, 知財実務, 投資・提携]
level: 応用
tags: [権利情報, 価値評価, 統計]
origin: 'Pakes・Schankerman（1984）の更新データによる価値推計'
related: [forward-citations, family-size, legal-status-search, application-vs-grant, count-is-not-value]
sources:
  - title: 'NBER Working Paper 5741 "How to Count Patents and Value Intellectual Property: Uses of Patent Renewal and Application Data"'
    url: https://nber.org/papers/w5741
    accessed: 2026-11-29
  - title: 'Brookings "Patent Renewal Data"（Pakes・Simpson、1989）'
    url: https://www.brookings.edu/articles/patent-renewal-data/
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  complements: [forward-citations, family-size]
  limited_by: [application-vs-grant, count-is-not-value]
method:
  questions: [権利者がその特許を価値ありと見て維持しているか, どの出願人が保有特許を選別して維持しているか]
  input:
    required: [登録日, 年金納付の履歴, 消滅日（権利状況）]
    optional: [国ごとの料金表, 出願人]
  output: [特許ごとの権利維持年数, 登録年のコホートごとの n 年目の維持率, 維持率の曲線]
  suitable_for: [権利者にとっての価値の推測, 出願人ごとの維持の運用の比較]
  unsuitable_for: [発明の技術的・社会的な価値の判断, 国をまたいだ比較, 登録から日の浅い特許の評価]
  quality_checks: [同じ国・同じ制度の中で比べる, 登録から 10 年に満たないコホートの比較を避ける, 被引用数やファミリーサイズと食い違わないか見る]
  human_judgment: [防御目的や税務上の整理など企業の方針の混ざりの読み]
---
# 権利維持年数と維持率

## 定義

権利維持年数は、特許が登録から消滅までに料金を払い続けた年数。維持率は、ある年の登録特許のうち、n 年目の年金（維持料）を払って権利が生きている割合。式は、n 年目の維持率 = n 年目に権利が存続する件数 / 登録された件数。

## 何が分かるか

特許権者は、権利を持ち続ける価値が年金より大きいときだけ料金を払う。この理屈から、各年の維持率と料金表を使えば、特許の価値の分布を推計できると Pakes らが示した [S1]。論文は、更新された年数と、同じ発明の保護を求めた国の数を組み合わせて、特許件数の数え方を改善し、権利の価値を推計している [S1]。

実務での読み方は単純で、長く維持されている特許は、権利者にとって価値が高い（事業に使っている、または交渉に使える）と推測する。逆に早期に放棄された特許は、事業で使われなかった可能性がある。

## 計算のしかた

必要なデータは、登録日・年金納付の履歴・消滅日（権利状況）。日本は J-PlatPat の経過情報、欧州は Espacenet や各国の登録簿で見られる。大量に集計するには、特許庁の標準データや PATSTAT の法的状態の情報を使う。登録年ごとのコホート（同期の集まり）を作り、維持率の曲線を描く。

## 具体例

（架空の例）2010 年登録の 100 件のうち、10 年目に 40 件が残っていれば、10 年維持率は 40%。出願人 X は 65%、出願人 Y は 25% なら、X のほうが保有特許を選別して維持している、あるいは事業との結びつきが強いと読める。Y が大量出願・早期放棄の運用だとすれば、件数の多さは強さを意味しない。

## 注意点

維持料の仕組みは国ごとに違い、年を追って料金が上がる国、一括納付できる国がある。維持率は料金表と制度の影響を強く受けるため、国をまたぐ比較には不向き。

さらに、維持は「権利者にとっての私的な価値」を表し、発明そのものの技術的価値や社会的価値とは限らない [S2]。企業の方針（防御目的の維持、税務上の整理）も混ざる。最近の登録分は、まだ打ち切られていないため維持率が高く見える（登録から 10 年に満たないコホートの比較は避ける）。（登録直後の特許の扱いは未検証）

## 関連

権利状況の確認は legal-status-search、出願と登録を混同する誤りは application-vs-grant。被引用数（forward-citations）・ファミリーサイズ（family-size）と併用すると、価値の代理指標の食い違いに気づける。
