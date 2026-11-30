---
id: cpc
title: 共通特許分類 CPC
title_en: Cooperative Patent Classification (CPC)
type: 検索技法
stage: [母集団作成]
purpose: [知財実務, 研究開発, 経営戦略]
level: 実務
tags: [特許分類, 母集団, 国際出願]
origin: 米国特許商標庁と欧州特許庁の共同（2010 年開始）
related: [ipc, fi-fterm, classification-keyword-combination, classification-revision, technology-convergence]
sources:
  - title: CPC 公式サイト About
    url: https://www.cooperativepatentclassification.org/about
    accessed: 2026-11-29
  - title: CPC 公式サイト Scheme and Definitions（改訂履歴）
    url: https://www.cooperativepatentclassification.org/cpcSchemeAndDefinitions
    accessed: 2026-11-29
  - title: WIPO 国際特許分類（IPC）のページ
    url: https://www.wipo.int/en/web/classification-ipc
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  alternative_to: [ipc]
  complements: [fi-fterm]
  limited_by: [classification-revision]
method:
  questions: [米国・欧州を含む母集団をどの CPC で細かく切るか, IPC では埋もれていた小さな技術群はあるか]
  input:
    required: [代表特許に付いている CPC]
    optional: [IPC だけで引いた場合の件数, 使う CPC の版]
  output: [技術の範囲に合う CPC のグループの一覧, IPC だけで引いた場合との件数の比較, 版を併記した検索式]
  suitable_for: [米国・欧州を含む母集団を IPC より細かく切る, 無料の検索サービスでの分類による絞り込み]
  unsuitable_for: [改訂で意味や範囲が変わった記号のままの年次比較]
  quality_checks: [改訂で記号の意味や範囲が変わっていないか確かめる, IPC だけで引いた場合と件数を比べる, 検索式に使った版を併記したか確かめる]
  human_judgment: [代表特許の選び方, 技術の範囲に合うグループの選び方]
---
# 共通特許分類 CPC

## 概要

共通特許分類（CPC: Cooperative Patent Classification）は、米国特許商標庁（USPTO）と欧州特許庁（EPO）が共同でつくった特許分類である。両庁がそれまで使っていた欧州特許分類（ECLA）と米国特許分類（USPC）を調和させたもので、2010 年に両庁のトップが合意して開発が始まった [S1]。国際特許分類（IPC）の基準と構造に沿うよう ECLA を修正してあるため、IPC の記号の延長として読める [S1]。

## 使う場面

- 米国・欧州の特許を含む母集団で、IPC より細かく技術を切りたいとき
- 無料の検索サービスで、分類を使った絞り込みをするとき（多くの無料データベースが CPC で検索できる）
- 環境・気候変動に関する技術の抽出（Y セクションの Y02 など。内容は未検証）

## 進め方

1. 代表特許を数件選び、付いている CPC を確認する（入力: 代表特許、出力: 候補記号）。
2. 記号を上位から下位へたどり、技術の範囲に合うグループを選ぶ。IPC と同じ形（例: H01M 4/00 のような「サブクラス＋メイングループ/サブグループ」）で表す。
3. IPC だけで引いた場合と件数を比べる。CPC のほうが細かく、IPC では埋もれていた小さな技術群が見えることがある。
4. 検索式には、使った版（例: 2026.08）を併記する。

## 具体例

（架空の例）電動車の充電技術を調べるとき、IPC だと B60L という大きな枠に広い技術が入る。CPC では同じ枠の中がさらに細かく分かれるので、無線給電だけの母集団を分類で作りやすい。

## 読み方と限界

- 改訂は IPC より頻繁で、近年は年 3 回程度（1 月・5 月・8 月）、最新は 2026 年 8 月施行の 2026.08 版である [S2]。2019〜2023 年は 2 月版も加わって年 4 回の時期があった [S2]。年次推移を見るとき、改訂で記号の意味や範囲が変わっていないかを確かめる。
- 付与は庁により運用が違う。米欧以外の公報にも付くが、付与の細かさは公報によって差がある（未検証）。
- 管理は両庁の共同実施グループ（CPC IG）が行う [S1]。

## 関連

[ipc] は国際共通の土台、[fi-fterm] は日本の特許庁独自の体系。日本・米国・欧州をまたぐ分析では、CPC と FI を併用して漏れを減らすことが多い。分類の改訂による注意は [classification-revision] を参照。
