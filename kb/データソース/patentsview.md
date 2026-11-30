---
id: patentsview
title: PatentsView
title_en: PatentsView
type: データソース
stage: [母集団作成, 分析]
purpose: [政策, 研究開発, 経営戦略]
level: 応用
tags: [統計, 出願動向, データ整備, 政策]
origin: 米国特許商標庁（USPTO）主任エコノミスト室
related: [uspto-open-data, filing-trend, applicant-name-normalization, citation-analysis, patstat]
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
# PatentsView

## 概要

PatentsView は、米国の特許データを研究や政策分析に使いやすい形に整えて無料で公開してきた仕組みで、USPTO の主任エコノミスト室が運営していた [S1]。収録範囲は、1976 年以降に登録された米国特許と、2001 年以降の特許出願である [S2]。料金は無料。

2026 年 3 月 20 日に USPTO のオープンデータポータル（ODP: Open Data Portal。uspto-open-data を参照）へ移行した [S1]。移行に伴い、検索画面・API・可視化・サポートの各機能は一時停止され、USPTO は更新した形で順次再開するとしている [S1]。データのダウンロードとデータ辞書は ODP から利用できる [S1]。

## できること

一括ダウンロードの表形式データでは、特許、発明者、出願人（譲受人）、分類、引用などを結びつけて集計できる。従来の API は公開前の検索条件で件数を数えるのに便利だったが、旧版の呼び出しは「410 Gone」（提供終了）を返すようになり、新版（27 のエンドポイント）はキーの取得が必要になった [S2]。ただし rOpenSci の記事は、新 API のキー申請の入口が外され、長期の提供は不確かだと述べている [S2]。

## 使いどころ

米国特許だけを対象に、発明者や出願人ごとの推移を研究論文の水準で集計する場面に向く。たとえば「ある技術分野で、米国特許を取る発明者の都市別の分布を年ごとに見る」といった分析である。世界横断の分析には、パッツタット（patstat）など別のデータが要る。

## 使い方の例

1. ODP の PatentsView データダウンロードの案内から、必要な表（特許、出願人、分類）をファイルで取得する [S1]。
2. 表を特許番号（`patent_id`）で結合し、分類ごとの年別件数を出す。
3. 出願人名は PatentsView 側で名寄せされた ID があるが、その精度の詳細は公式ページで確かめていない（未検証）。

## 注意点

移行の最中で、ページの場所・API の仕様・提供機能が短期間で変わっている。この項目は 2026 年 3 月時点の公式告知と同時期の解説に基づくため、使う前に最新の案内を確認すること。問い合わせ先は USPTO のオープンデータポータル支援窓口とされている [S1]。収録は米国特許に限られ、公開までの遅れで直近の出願は欠ける。
