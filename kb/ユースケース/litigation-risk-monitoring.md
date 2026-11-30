---
id: litigation-risk-monitoring
title: 係争リスクの監視
title_en: Patent Litigation Risk Monitoring
type: ユースケース
stage: [母集団作成, 分析, 解釈, 報告・活用]
purpose: [知財実務, 事業開発, 経営戦略]
level: 実務
tags: [権利情報, 審査, 競合分析, 品質管理, 経営判断]
origin: 米国特許商標庁（USPTO）の審判部（PTAB）統計の公開（公式サイト）
related: [sdi-monitoring, fto-search, legal-status-search, invalidity-search, claim-analysis, prosecution-history-analysis]
sources:
  - title: USPTO PTAB Statistics
    url: https://www.uspto.gov/patents/ptab/statistics
    accessed: 2026-11-29
  - title: WIPO Patent Analytics
    url: https://www.wipo.int/en/web/patent-analytics
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# 係争リスクの監視

## 概要

知財部門や法務部門が、自社の製品や事業に対して他社から特許の警告・訴訟が起きる可能性を、継続的に見張る場面である。一度きりの侵害予防調査（FTO: Freedom to Operate）と違い、新しい公開特許、権利の状態の変化、競合や特許管理会社の動きを定期的に確認する。定期監視（SDI: Selective Dissemination of Information）の仕組みを、係争リスクの観点で使う用途にあたる。

## 答える問い

- 自社製品に関係しそうな新しい特許が公開・登録されていないか
- すでに把握している他社の特許は、まだ有効か（権利の維持、放棄、無効、権利者の変更）
- 同じ技術分野で訴訟や無効審判を多く起こしている出願人は誰か
- 自社の事業を狙った特許の取得が、分割出願や継続出願で続いていないか
- 無効にできる先行技術はあるか

## 進め方

1. 目的設定: 監視する製品・技術・地域を絞る。広げすぎると確認が追いつかない。
2. 母集団作成: 製品の構成要素ごとに、分類とキーワードで検索式を作り、定期的に新着を取る（sdi-monitoring）。検索式は記録して、変更履歴を残す（search-strategy-documentation）。
3. 分析: 新着特許の請求項を、自社製品の構成と比べる（claim-analysis）。権利状況（legal-status-search）と審査経過（prosecution-history-analysis）で、権利範囲と有効性を確かめる。
4. 解釈: 抵触の可能性があるものは、無効資料調査（invalidity-search）で対抗手段を準備する。権利者の動向（出願の多さ、過去の権利行使）を加味する。
5. 報告: 件数でなく、リスクの高いものの短いリストと対応案を経営層に出す。

## 成果物の例

- 月次の監視レポート（新着件数、要確認の特許、対応の状態）
- 他社特許ごとの、構成要件と自社製品の対応表
- 無効の見込みと費用の目安をまとめた対応方針メモ

## 公開事例

米国では、特許の有効性を争う手続（当事者系レビューなど）の件数や結果が、USPTO の審判部（PTAB）の統計として公開されている。月次の報告書、四半期のまとめ、特別な調査報告などが掲載されている [S1]。こうした公開統計は、どの技術分野で争いが多いかを大づかみに見るのに使える。ただし、機関ごとの統計の定義は異なり、ページには制度別の詳しい説明はない（制度の詳細は未検証）。WIPO は、特許の状況の分析が、権利の状態のデータをもとに特許の有効性を調べるのにも使えると述べる [S2]。

## 注意点

- 監視の対象を広げすぎると、確認の質が落ちる。優先順位を決める。
- 件数が多い出願人が、すべて危険とは限らない。実際に権利行使をしているかを別の情報で確かめる。
- 出願人名の表記ゆれや、譲渡・合併による変更で見落としが起きる（applicant-name-normalization、applicant-change）。
- 検索式が古いまま運用されると、新しい用語の特許を逃す。定期的に見直す。
- 本項目は一般的な監視の進め方の整理で、訴訟件数の具体的な数値は載せていない。法的判断は弁理士・弁護士に相談する。
