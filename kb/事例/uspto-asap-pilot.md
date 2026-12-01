---
id: uspto-asap-pilot
title: 'USPTO の AI による審査前の自動検索の試行（ASAP!）'
title_en: 'USPTO Artificial Intelligence Search Automated Pilot Program (ASAP!)'
type: 事例
stage: [母集団作成, 解釈]
purpose: [知財実務, 政策]
level: 実務
tags: [生成AI, 機械学習, 審査, 特許分類, 政策]
origin: '米国特許商標庁 USPTO（2025〜2026 年）'
related: [prior-art-search, semantic-search, cpc, uspto-open-data, prosecution-history-analysis]
sources:
  - title: 'Artificial Intelligence Search Automated Pilot Program - CLOSED（USPTO）'
    url: https://www.uspto.gov/patents/initiatives/automated-search-pilot-program
    accessed: 2026-12-01
verification: 一部未検証
status: 現行
next_review: 2027-03-01
updated: 2026-12-01
relations: {}
---
# USPTO の AI による審査前の自動検索の試行（ASAP!）

## 概要

米国特許商標庁（USPTO: United States Patent and Trademark Office）が、審査官が審査に着手する前に AI で先行技術を自動で探し、その結果を出願人に知らせる試行（ASAP!: Artificial Intelligence Search Automated Pilot Program）である [S1]。結果は「自動検索結果通知（ASRN: Automated Search Results Notice）」として送られ、最大 10 件の文献が AI の判断した関連の高い順に並ぶ [S1]。2026 年 6 月 1 日以降は申請を受け付けておらず、試行は終了している [S1]。

## 背景

審査の質と効率を、審査前の自動検索で上げられるかを確かめるための、概念実証の位置づけである [S1]。対象は 2025 年 10 月 20 日から 2026 年 4 月 20 日までに出願された、継続出願でない通常の米国の特許出願で、明細書・請求項・要約を DOCX 形式で出したものに限られた [S1]。

## 特許情報の使い方

公開の説明によると、AI はその出願に付いた共通特許分類（CPC: Cooperative Patent Classification）と、請求項・要約を含む明細書から文脈を読み取り、米国の特許・公開公報と、外国の特許庁の公報を収めた USPTO のデータベースから似た文献を探して順位を付ける [S1]。模型は、公開の特許データ（開示の文章・特許分類・文献の引用・人が付けた類似度の評価）で学習させている [S1]。出願人・発明者・権利者の情報は、偏りを避けるために学習データから除いたと説明している [S1]。

検索の手がかりとして、分類（cpc）と文章の意味の近さ（semantic-search）の両方を使う設計であり、分類とキーワードを組み合わせる従来の検索と同じ考え方を AI に持ち込んだものと読める。

## 結果

公式ページに示された集計では、参加の申請 169 件のうち 76 件が認められた [S1]。USPTO は当初、少なくとも 1,600 件を受け入れる計画だったため、参加は計画を大きく下回った [S1]。認められた件は技術の担当部門ごとに 2〜18 件で、通信・電気系の部門に寄っていた [S1]。審査の質や出願人の行動がどう変わったかという評価の結果は、本項の取得日の時点で公式ページに出ていない（未検証）。

制度の上の扱いとして、通知への応答は求められず、審査官は通知の文献を自分の検索で見つけた文献と同じように検討する [S1]。出願人は通知を見て、審査前の補正、審査の繰り延べ、取り下げによる手数料の返還などを選べる [S1]。通知は包袋に入り、出願の公開後は誰でも見られる [S1]。

## 学び

- 公的機関の AI 検索も、上位 10 件という少数の候補を出すところまでで、新規性・進歩性の判断は審査官に残している。先行技術調査（prior-art-search）で AI を使うときの線引きと同じである
- 通知は包袋に残るため、審査経過の分析（prosecution-history-analysis）では、今後は「AI が挙げた文献」と「審査官が拒絶に使った文献」を分けて読める可能性がある
- 学習データから出願人の情報を外すという偏りへの手当ては、自前で AI を使う分析でも参考になる

## 注意

AI の検索の精度・公平性のデータは公表されておらず、外部の専門家からは拡大の前に公開を求める声がある（未検証）。参加が 76 件と少ないため、試行の結果から一般的な効果を言うのは難しい。後継の試行の有無は、公式ページの更新を待って確かめる。
