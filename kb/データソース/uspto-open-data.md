---
id: uspto-open-data
title: USPTO オープンデータポータル
title_en: USPTO Open Data Portal (ODP)
type: データソース
stage: [母集団作成, 前処理, 分析]
purpose: [知財実務, 政策, 研究開発]
level: 応用
tags: [統計, データ整備, 権利情報, 審査]
origin: 米国特許商標庁（USPTO）
related: [patentsview, global-dossier, patstat, legal-status-search, filing-trend]
sources:
  - title: PatentsView migrating to USPTO Open Data Portal on March 20（USPTO、2026 年 3 月 18 日付）
    url: https://www.uspto.gov/subscription-center/2026/patentsview-migrating-uspto-open-data-portal-march-20
    accessed: 2026-11-29
  - title: Breaking Release of the patentsview R Package（rOpenSci、2026 年 3 月）
    url: https://ropensci.org/blog/2026/03/10/patentsview-breaking-release/
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# USPTO オープンデータポータル

## 概要

オープンデータポータル（ODP: Open Data Portal）は、USPTO が自らのデータを公開する窓口で、data.uspto.gov にある。2026 年 3 月 20 日に、研究用データ基盤の PatentsView（patentsview）がここへ移された [S1]。USPTO は理由を、長期の持続性・信頼性・幅広い利用のためと説明している [S1]。料金は、データのダウンロードについて無料とされる（未検証。公式のカタログ記述を検索で見たが、そのページは開けていない）。

## できること

PatentsView のデータダウンロードとデータ辞書は ODP から使える [S1]。USPTO の特許審判部（PTAB）の API も ODP に移ったとの案内が検索で見つかった（未検証）。ODP の API を使うには API キーが要り、データのダウンロード自体にはキーが要らないとされる（未検証）。サイト本体は画面の描画に時間のかかる作りで、今回は本文を取得できなかった。

## 使いどころ

米国特許の公開データを、機械で取り込んで分析する場面に向く。たとえば、特定の技術分野の米国特許を年ごとに集計したいとき、PatentsView 由来のダウンロード表を取得して結合する。経過情報や審判の情報を自動で取りたいときは、API の利用を検討する。世界横断ならパッツタット（patstat）、1 件ごとの審査経過ならグローバル・ドシエ（global-dossier）が向く。

## 使い方の例

1. data.uspto.gov で目的のデータ（PatentsView のダウンロードなど）の案内を探す [S1]。
2. 表データを取得し、特許番号で結合して集計する。
3. API を使う場合は、公式の案内に従って API キーを取得する（取得手順は変更されている可能性があり、公式で確認すること）。

## 注意点

移行の最中で、PatentsView の検索・API・可視化・支援は一時停止され、再開は順次とされた [S1]。旧 API は提供を終え、新しい API はキーが必要になり、長期の見通しは不確かだと指摘されている [S2]。問い合わせ先は ODP の支援窓口とされる [S1]。仕様は短期間で変わるため、最新の公式案内を使う前に確かめること。
