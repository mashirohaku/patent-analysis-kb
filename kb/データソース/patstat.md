---
id: patstat
title: PATSTAT
title_en: EPO Worldwide Patent Statistical Database (PATSTAT)
type: データソース
stage: [母集団作成, 前処理, 分析]
purpose: [経営戦略, 研究開発, 政策]
level: 応用
tags: [統計, 出願動向, データ整備, 権利情報]
origin: 欧州特許庁（EPO）
related: [filing-trend, family-analysis, citation-analysis, applicant-name-normalization, espacenet, patentscope]
sources:
  - title: EPO PATSTAT（欧州特許庁の公式ページ）
    url: https://www.epo.org/en/about-us/observatory-patents-and-technology/observatory-tools/patstat
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# PATSTAT

## 概要

PATSTAT は欧州特許庁（EPO）が提供する、世界の特許公報の書誌・法的状態・手続きのデータを集めた統計用のデータセットである。EPO は「統計分析の土台となるデータセット」と位置づけ、100 か国超・1 億 2,500 万件超の特許出願を収めるとしている [S1]。製品は PATSTAT Global と PATSTAT EP Register の 2 種類で、公式ページには 2026 年秋版の案内が出ている [S1]。

料金は入口によって異なる。技術情報プラットフォーム（TIP: Technology Intelligence Platform）での利用と、TIP 経由で配布される一括データ（PATSTAT Global と EP Register）は無料とされる [S1]。一方、EPO がホストする関係データベースを SQL で検索する PATSTAT Online は購読制の有料サービスで、無料試用がある [S1]。公式ページに価格の数字は載っていない [S1]。EPO の販売ページや価格表に購読型・単発版の価格が別にあるとの情報も得たが、ページ間で金額が食い違っており確認できていない（未検証）。金額は利用前に EPO へ直接確かめること。

## できること

PATSTAT はデータベース本体で、画面から検索する道具ではない。出願・公開・登録の情報、出願人・発明者、分類、引用、パテントファミリー、法的状態などを表（テーブル）に分けて持ち、SQL で自由に集計できる [S1]。PATSTAT Online では標準の SQL で問い合わせ、結果の一部を取り出せる [S1]。TIP では計算資源も使って分析を回せる [S1]。

## 使いどころ

国・年・技術分野をまたぐ集計に向く。たとえば「ある技術分野で、主要国の出願件数が年ごとにどう動いたか」を件数表にする、ファミリー単位で重複を除いて国際出願の傾向を見る、引用の関係を集めて被引用数を出す、といった使い方である。パテントマップ用に数万件を取り出す画面型の検索（エスパスネット（espacenet）など）と違い、数百万件を一度に集計できる点が強みである。学術論文の引用も多く、EPO は PATSTAT に言及する学術論文が 6,600 本超あるとしている [S1]。

## 使い方の例

1. 無料で試すなら TIP の利用登録をして、分析環境から PATSTAT に接続する [S1]。
2. 出願の表と技術分類の表を結び、対象分類の出願を年ごとに数える SQL を書く（概念の例）。
3. 出願人の表記ゆれを整えたうえで（出願人の名寄せ（applicant-name-normalization））、ファミリー単位で数え直す。

## 注意点

SQL の知識が要るため、入門者には重い。出願人名は名寄せされていないので、企業別の集計には自前の整理が要る。公開までの遅れ（18 か月）で直近の出願は欠ける。国によって収録の深さが異なり、更新の予定は公式ページに固定の日程が書かれていない（各庁からの提供に従って更新される）[S1]。有料の入口がある点を、予算を組む前に確かめること。
