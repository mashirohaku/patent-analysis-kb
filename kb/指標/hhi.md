---
id: hhi
title: 集中度（ハーフィンダール・ハーシュマン指数 HHI）
title_en: Herfindahl-Hirschman Index
type: 指標
stage: [分析, 解釈]
purpose: [経営戦略, 投資・提携, 政策]
level: 実務
tags: [統計, 競合分析, 出願動向]
origin: 産業組織論の集中度指標（特許への応用は各種研究）
related: [applicant-ranking, rta, portfolio-analysis, patent-map, applicant-name-normalization, applicant-change]
sources:
  - title: U.S. Department of Justice, Herfindahl-Hirschman Index
    url: https://www.justice.gov/atr/herfindahl-hirschman-index
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  requires: [applicant-name-normalization]
  limited_by: [applicant-change]
method:
  questions: [この分野の出願は少数の出願人に偏っているか, 集中が進んでいるか、新規参入で分散しているか]
  input:
    required: [名寄せ済みの出願人ごとの出願件数]
    optional: [出願年（推移を見るとき）, 共同出願の出願人の一覧]
  output: ["HHI の値（% なら 0〜10,000、比なら 0〜1）", 年ごとの HHI の推移, 出願人数を添えた比べ]
  suitable_for: [上位が突出しているか全体が均等かの判断, 集中度の推移の把握]
  unsuitable_for: [質や事業の規模の比較, 商品市場向けの目安での集中の断定]
  quality_checks: [名寄せの精度を確かめる, "% と比のどちらで計算したかを書く", 出願人数と一緒に報告する]
  human_judgment: [分野の切り方（広さ・狭さ）, 共同出願を全員に数えるか按分するか]
---
# 集中度（HHI）

## 定義

ハーフィンダール・ハーシュマン指数（HHI: Herfindahl-Hirschman Index）は、市場や集団の集中の度合いを 1 つの数字にする指標である。各主体のシェア（%）を 2 乗して足し合わせる [S1]。

HHI = Σ（シェア）²

主体が多数で同じ大きさなら 0 に近づき、1 社が全部を占めれば 10,000 になる [S1]。シェアを 0〜1 の比で計算する流儀もあり、その場合は 0〜1 の範囲になる。どちらで計算したかを必ず書く。

## 何が分かるか

特許分析では、ある技術分野の出願が少数の出願人に偏っているか、多くの出願人に分散しているかを見るのに使う。上位 5 社のシェア合計（集中率）は上位の見え方しか示さないが、HHI は全員のシェアを使うので、上位が突出しているか全体が均等かの違いが数字に出る。

参考として、米国司法省が示す市場の目安は、1,000〜1,800 が中程度の集中、1,800 超が高い集中である（2023 年の合併ガイドラインの記述として同ページに掲載）[S1]。この閾値は商品市場向けで、特許の出願人分布にそのまま当てはめてよいかは別問題である（未検証）。

## 計算のしかた

1. 対象の母集団（技術分野・期間）を決める
2. 出願人ごとの件数を数える。名寄せ（子会社・社名変更を親にまとめる）を先に行う
3. 件数を総件数で割ってシェア（%）にし、2 乗して合計する

データは J-PlatPat、PATSTAT、PatentsView などから取れる。年ごとに計算すれば、集中が進んでいるか、新規参入で分散しているかの推移が見られる。

## 具体例

（架空の例）ある技術分野の出願人が 4 者で、シェアが 30%、30%、20%、20% なら HHI は 900 + 900 + 400 + 400 = 2,600 となる。同じ件数で 10 者が 10% ずつなら HHI は 1,000 で、同じ上位者数でも集中度は大きく違う [S1 の計算例と同じ数値]。

## 注意点

- 名寄せの精度に結果が左右される。子会社を別の出願人と数えると集中度が実際より低く出る
- 共同出願は、全員に 1 件ずつ数えるか、按分するかで値が変わる。方法を固定して書く
- 分野の切り方（広すぎると平均化され、狭すぎると少数に偏る）で値が変わる
- 件数ベースなので、質や事業の規模は反映されない（[count-is-not-value](count-is-not-value.md)）
- 出願人の数が少ないと、それだけで値が大きくなる。出願人数と一緒に報告する

## 関連

出願人別の順位は [applicant-ranking](applicant-ranking.md)、分野ごとの偏りは [rta](rta.md)、名寄せは [applicant-name-normalization](applicant-name-normalization.md)。
