---
id: applicant-change
title: 譲渡・合併・子会社で出願人が変わる
title_en: Applicant Changes by Assignment, Merger and Subsidiaries
type: 落とし穴
stage: [母集団作成, 前処理, 分析]
purpose: [経営戦略, 投資・提携, 知財実務]
level: 実務
tags: [競合分析, データ整備, M&A]
origin: WIPO 特許分析ハンドブック（出願人名のクリーニングの注意）
related: [applicant-name-normalization, applicant-ranking, ma-due-diligence, competitor-benchmarking, portfolio-analysis]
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
# 譲渡・合併・子会社で出願人が変わる

## 何が起きるか

特許の出願人欄は、出願した時点の名義です。その後に権利が譲渡されたり、会社が合併・分割・社名変更をしたり、グループ内の子会社が出願したりすると、同じ企業グループの技術が別々の名前に散らばります。出願人ランキングやシェアをそのまま読むと、ある企業の実力を小さく見積もったり、すでに他社へ移った特許を自社の資産と数えたりします。

## なぜ起きるか

公報に載る出願人は、公開の時点で書かれた名義です。出願人名の表記は国や年代でゆれるうえ、名義変更は公報の書誌には反映されず、別の登録情報（権利者の移転記録など）に残ることが多い、というのが一般的な理解です（未検証）。WIPO の手引きは、出願人名の整理に機械学習が使われていること自体を紹介しており [S1]、名前のそのままの集計が信頼できない前提がうかがえます。また、同じ出願を指す国別の公報で出願人名や国コードの書き方が異なることもあります [S2]。

## 具体例

（架空の例）A 社が 2015 年に出した特許を 2020 年に B 社へ譲渡したとします。2023 年に出願人別の件数を数えると、A 社の名義のまま公報に残っているので A 社の件数に入ります。いま権利を持つのは B 社なので、B 社の技術力を見るときは取りこぼします。

別の（架空の）例として、持株会社制に移った C グループでは、事業会社の子会社名義で出願が増えています。親会社名だけで検索すると、グループ全体の 3 割しか拾えません。

## 防ぎ方

- 出願人名は名寄せ（表記ゆれの統一）をしたうえで、親会社・子会社・旧社名を対応表でグループ単位にまとめる
- 譲渡や合併の履歴を、特許庁の権利者の移転記録など別のデータで確かめる。「出願時の名義」と「現在の権利者」を分けて持つ
- 自社のためなら現在の権利者、技術の源流を見るなら出願時の名義、と分析の目的で使い分ける
- M&A の前後で件数が急に動いたら、技術の変化ではなく名義の変化を疑う

## 関連

名寄せの方法は出願人の名寄せ（applicant-name-normalization）、ランキングの読み方は出願人ランキングとシェア（applicant-ranking）、買収対象の評価は M&A・投資の知財デューデリジェンス（ma-due-diligence）を参照。
