---
id: family-analysis
title: ファミリー分析・国別の出願戦略
title_en: Patent Family Analysis
type: 分析手法
stage: [前処理, 分析, 解釈]
purpose: [経営戦略, 事業開発, 知財実務]
level: 実務
tags: [国際出願, 出願動向, 競合分析, 統計]
origin: 特許統計の標準的な手法（パリ条約優先権・PCT の制度に基づく）
related: [family-size, patent-family-search, family-double-counting, country-filing-differences, filing-trend, applicant-ranking, epo-plastics-2021]
sources:
  - title: WIPO PCT FAQ（優先期間・国際公開・国内移行の時期）
    url: https://www.wipo.int/pct/en/faqs/faqs.html
    accessed: 2026-11-29
  - title: EPO Patent families（単純ファミリーと拡大ファミリーの案内）
    url: https://www.epo.org/en/searching-for-patents/helpful-resources/first-time-here/patent-families
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  complements: [family-size]
  limited_by: [family-double-counting, country-filing-differences]
  demonstrated_by: [epo-plastics-2021]
method:
  questions: [発明の数で比べると出願人の差はどうなるか, 競合はどの国の市場を重視しているか, 海外出願の比率や特定国への出願は増えているか]
  input:
    required: [母集団の各出願のファミリーの識別子, ファミリーごとの出願先の国・地域]
    optional: [出願人, 出願年, PCT 出願の国内移行の有無]
  output: [国別のファミリー数, 出願先の数の分布, 母国のみのファミリーの比率, 出願人別・年別の国の組み合わせ]
  suitable_for: [二重計上を避けた発明の数での比較, 競合が重視する市場の把握, 事業展開の推測]
  unsuitable_for: [出願先の数から個別案件の発明への期待を断定すること, 国が出そろっていない直近の出願の評価]
  quality_checks: [ファミリーの定義（単純・拡大）を決めて記録したか, PCT 出願の国内移行の有無を見たか, 直近の出願の時間差を考慮したか, 拡大ファミリーが関連の薄い出願を束ねていないか]
  human_judgment: [目的に合うファミリーの定義の選び方]
---
# ファミリー分析・国別の出願戦略

## 概要

同じ発明について各国で出された出願のまとまり（パテントファミリー）を単位に、どの国に出しているか、どれだけ広げているかを見る手法です。出願を「発明の数」に直すことと、企業が事業をどの国で守ろうとしているかを読むことの、2 つの目的があります。

## 使う場面

- 二重計上を避け、発明の数で出願人を比べたいとき（family-double-counting の対策）
- 競合が重視する市場（出願先の国）を知りたいとき
- 海外出願の比率や、特定国への出願の増減から事業展開を推測したいとき

## 進め方

1. 母集団の各出願に、ファミリーの識別子を付ける。EPO は、優先権で結ばれた「単純ファミリー」と、それより広く関連を取る「拡大ファミリー」を区別して案内している [S2]。どの定義を使うかで件数が変わるため、先に決めて記録する。
2. ファミリー単位に集約する。1 ファミリー＝1 発明として数え直す。
3. ファミリーごとに出願先の国・地域の集合を作る。出力は、国別のファミリー数、出願先の数の分布、母国のみのファミリーの比率。
4. 出願人別・年別に、国の組み合わせを比べる。
5. 時間差を考慮する。優先期間は最初の出願から 12 か月、国際出願（PCT）の国際公開は優先日から約 18 か月、各国への国内移行は通常 30 か月が目安である [S1]。直近の出願は、まだ国が出そろっていない。

## 具体例

（架空の例）電動工具の母集団で、A 社は日本の出願が 1,000 件あるが、複数国に出願したファミリーは 100 ファミリーだった。B 社は日本の出願 300 件のうち 200 ファミリーが米国・欧州・中国にも出ていた。件数では A 社が上回るが、国際展開の厚みは B 社が大きい。

## 読み方と限界

- 多くの国に出すのは費用がかかるため、出願先の数は発明への期待の高さを映すと考えられる。ただし、根拠は統計的な傾向であり、個別案件では例外がある。
- 母国への出願は、自国の産業の規模や制度で件数が変わる。国の出願傾向の違いは country-filing-differences を参照。
- PCT 出願は、国内移行するまでは特定の国に結びついていない。国内移行の有無を見ないと、出願先を過大に読む。
- 拡大ファミリーは、関連の薄い出願まで束ねることがある。分析の目的に合う定義を選ぶ。

## 関連

ファミリーの大きさを指標にしたものは family-size、ファミリーを探す調査は patent-family-search、二重計上の誤りは family-double-counting。
