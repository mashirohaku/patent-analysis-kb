---
id: family-double-counting
title: ファミリーの二重計上
title_en: Double Counting of Patent Family Members
type: 落とし穴
stage: [前処理, 分析]
purpose: [経営戦略, 研究開発, 知財実務]
level: 入門
tags: [統計, 出願動向, 国際出願]
origin: WIPO 特許分析ハンドブック・マニュアル（件数の数え方）
related: [family-analysis, family-size, filing-trend, country-filing-differences, patent-family-search]
sources:
  - title: WIPO Patent Analytics Handbook, Chapter 1 Introduction
    url: https://wipo-analytics.github.io/handbook/introduction.html
    accessed: 2026-11-29
  - title: WIPO Patent Analytics Manual, Chapter 5 Datafields
    url: https://wipo-analytics.github.io/manual/datafields.html
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# ファミリーの二重計上

## 何が起きるか

同じ発明を複数の国・地域に出願すると、公報は国ごとに別々に出ます。これらを 1 件ずつ数えると、1 つの発明が国の数だけ膨らみ、出願件数や企業の保有数を過大に見積もります。海外出願が多い企業ほど、数が大きく見えます。

## なぜ起きるか

発明を単位にするには、同じ優先権の主張でつながる公報をひとまとめにしたパテントファミリーで数えます。WIPO の手引きは、件数の数え方として優先日・出願・ファミリーの 3 通りを説明しています [S1]。ファミリー件数は各ファミリーの最初の出願だけを数え、ファミリーメンバー件数はつながる全文献を数えるため、同じデータでも数字が大きく変わります [S2]。さらに、複数の優先権の親を持つ特許があり、きれいに 1 対多にならない場合もあります [S2]。ファミリーの定義にも幅があり、優先日の組み合わせが同じ範囲に限る狭い定義（単純ファミリー）と、間接的なつながりまで含める広い定義（拡張ファミリー）があります。定義が違うと同じ特許でも件数が変わります（欧州特許庁の定義の細部は未検証）。

## 具体例

（架空の例）ある企業が日本で 1 件出し、その優先権で米国・欧州・中国へ出願した発明があるとします。公報単位では 4 件、ファミリー単位では 1 件です。日本だけの出願が中心の B 社と比べると、公報単位では A 社が 2 倍に見えても、ファミリー単位では同程度ということがあります。

## 防ぎ方

- 件数の単位（公報・出願・ファミリー）を、グラフや表に必ず書く
- 企業間・国間の比較は、ファミリー単位で数え直したものと並べて見る
- ファミリーの定義（単純か拡張か）を揃え、検索式の記録に残す
- 国際出願（PCT）の公報や、国内移行後の出願が別々に入っていないか確かめる。WO の調査報告書だけの再公開は、特許庁の動きを調べるのでない限り数えない [S2]
- ファミリー単位で数えた場合でも、被引用数などは重複を除いて数える

## 関連

ファミリー分析・国別の出願戦略（family-analysis）、ファミリーサイズ（family-size）、出願件数の推移分析（filing-trend）を参照。国ごとの出願の性格の違い（country-filing-differences）も合わせて読むと、数字の偏りを説明しやすくなる。
