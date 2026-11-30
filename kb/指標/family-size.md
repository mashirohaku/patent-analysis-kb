---
id: family-size
title: 'ファミリーサイズ'
title_en: 'Patent Family Size'
type: 指標
stage: [分析, 解釈]
purpose: [経営戦略, 知財実務, 投資・提携]
level: 実務
tags: [国際出願, 価値評価, 権利情報]
origin: 'Lanjouw・Pakes・Putnam（1998）らが価値の代理指標として使用'
related: [patent-family-search, family-analysis, family-double-counting, forward-citations, patent-renewal, oecd-patent-quality-indicators]
sources:
  - title: 'NBER Working Paper 5741 "How to Count Patents and Value Intellectual Property: Uses of Patent Renewal and Application Data"'
    url: https://nber.org/papers/w5741
    accessed: 2026-11-29
  - title: 'EPO Patent families（DOCDB 簡易ファミリーと INPADOC 拡大ファミリーの案内）'
    url: https://www.epo.org/en/searching-for-patents/helpful-resources/first-time-here/patent-families
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  complements: [forward-citations, patent-renewal]
  limited_by: [family-double-counting]
  validated_by: [oecd-patent-quality-indicators]
method:
  questions: [出願人が価値を高く見込んでいる発明はどれか, 競合はどこの市場に力を入れているか]
  input:
    required: [優先権の主張関係（出願どうしのつながり）]
    optional: [ファミリー内の出願国・地域, 使うファミリーの定義（簡易か拡大か）]
  output: [ファミリーごとの文献の数, ファミリーごとの重複しない国・地域の数, 同じ分野の平均との比べ]
  suitable_for: [国内だけの出願が多い母集団から本命を絞り込む, 競合が力を入れる市場の推測]
  unsuitable_for: [技術的に優れているかどうかの判断, ファミリーが出そろわない公開前の出願の評価]
  quality_checks: [簡易ファミリーか拡大ファミリーかを決めて書く, 母集団内のファミリーの重複を取る, 公開前の新しい出願が多くないか確かめる]
  human_judgment: [PCT 経由の一括移行や資力の差を価値と分けて読む]
---
# ファミリーサイズ

## 定義

同じ発明に基づく出願群（パテントファミリー）に含まれる文献の数、またはその発明の権利を求めた国・地域の数。式は、ファミリーサイズ = ファミリーに属する出願（公報）の数。国数で数える場合は、ファミリー内の重複しない国・地域の数。

ファミリーの作り方には種類がある。欧州特許庁（EPO）のデータベースには、同じ優先権を共有する出願をまとめる簡易ファミリー（DOCDB）と、関連をより広くたどる拡大ファミリー（INPADOC）がある [S2]。どちらで数えるかで、同じ発明でも数が変わる。

## 何が分かるか

海外の出願には翻訳費用や代理人費用がかかるため、出願人は価値が高いと見込む発明にだけ多くの国で権利を求めやすい。そのためファミリーサイズが大きい特許は、出願人が価値を高く見積もっている発明だと解釈される。Lanjouw らは、特許が更新された年数と、同じ発明で保護を求めた国の数を、特許の価値を測る材料として使っている [S1]。

実務では、国内だけの出願が大半の母集団から、海外にも展開している少数の「本命」を選ぶ絞り込みに使われる。

## 計算のしかた

必要なデータは優先権の主張関係（出願どうしのつながり）。無料で取れるのは Espacenet（簡易ファミリー・拡大ファミリーを表示）や、公開されている PATSTAT 系のデータセットなど。ファミリーの ID ごとに文献数・国数を集計する。

## 具体例

（架空の例）日本で出願した特許 D が、米国・欧州特許庁・中国・韓国にも出願され、ファミリーの国・地域が 5 つあるとする。同じ分野の日本国内のみの出願の平均が 1 なら、D は出願人が海外での事業を見込んでいる発明だと読める。競合のファミリーサイズを並べれば、どこの市場に力を入れているかが推測できる。

## 注意点

ファミリーの定義が違うと数が合わない。また、母集団内でファミリーの重複を取らずに数えると二重計上になる（family-double-counting 参照）。

出願人の大きさや分野で傾向が異なる。国際特許出願（PCT）経由で一括して多くの国に移行する出願人と、必要な国だけに絞る出願人とでは、同じ価値でも数が異なる。ファミリーサイズが大きい＝技術的に優れている、とは限らず、費用を払う資力の差も混じる（未検証）。公開前の出願は、まだファミリーが出そろっていないため小さく出る。

## 関連

国別の出願戦略を読む family-analysis、ファミリーの探し方を扱う patent-family-search。被引用数（forward-citations）や権利維持年数（patent-renewal）と組み合わせると、価値の見立てを多面的に確認できる。
