---
id: medspal
title: 'MedsPaL（医薬品の特許とライセンスの状況のデータベース）'
title_en: 'MedsPaL: Medicines Patents and Licences Database'
type: データソース
stage: [母集団作成, 分析]
purpose: [政策, 知財実務, 投資・提携]
level: 実務
tags: [権利情報, 政策, 提携, 国際]
origin: '医薬品特許プール（MPP、2016 年 10 月公開）'
related: [legal-status-search, fto-search, mpp-licensing-prioritisation, licensing-opportunity, policy-making, espacenet, wipo-covid-vaccines-2022]
sources:
  - title: 'MedsPaL（Medicines Patent Pool 公式サイト）'
    url: https://medicinespatentpool.org/what-we-do/medspal
    accessed: 2026-12-02
  - title: 'Ten years of MedsPaL: advancing transparency for access to health technologies（Medicines Patent Pool、2026 年 11 月 2 日）'
    url: https://medicinespatentpool.org/news-publications-post/ten-years-of-medspal-advancing-transparency-for-access-to-health-technologies
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  complements: [legal-status-search, espacenet]
---
# MedsPaL（医薬品の特許とライセンスの状況のデータベース）

## 概要

MedsPaL は、医薬品特許プール（MPP: Medicines Patent Pool）が運営する、医薬品などの特許とライセンスの状況を国ごとに調べられる無料のデータベースである [S1]。MPP は、国際的な保健の資金機関 Unitaid が設立し、主な資金を出している [S1][S2]。データベースの本体は www.medspal.org にある [S1]。

2016 年 10 月に、HIV・C 型肝炎・結核の薬を対象に始まった [S1]。2017 年 12 月に世界保健機関（WHO: World Health Organization）の必須医薬品モデルリストに載る特許のある薬すべてへ広げ、2020 年に新型コロナの治療薬、2024 年に画面の作り直しを行った [S1]。

公開 10 年の記事によれば、2026 年 9 月時点で 217 の製品（薬 194・ワクチン 15・技術の基盤 8）と 460 の製剤を収録し、203 の法域にわたる 33,800 件の国内の特許出願、86 件の公開のライセンス、13 の規制当局のデータ保護（承認の資料の独占期間）の情報を持つ [S2]。始めたときの約 4,000 件から大きく増えている [S2]。

## できること

- 製品ごとに、国・地域ごとの特許出願の状況と、公開されているライセンスを調べる [S1][S2]
- 詳しい絞り込み、検索の保存、更新の通知を使う [S1]
- 規制当局によるデータ保護の情報を確かめる [S2]

特許の情報は、各国・地域の特許庁と協力して集めている [S1]。一括ダウンロードや API の有無は、本項では確かめていない（未検証）。

## 使いどころ

国際機関・調達機関・政府・製薬会社・研究者・市民団体が使う [S2]。公式の記事では、医薬品の調達を行う団体が仕入れ先の判断に、国連開発計画の保健の調達の部門が調達の判断とリスクの管理に、WHO の必須医薬品リストの事務局が特許が市場に与える影響の把握に使うと紹介されている [S2]。

特許の分析の中では、次の場面に向く。

- 権利状況調査（legal-status-search）で、ある薬の特許が低・中所得国でどこまで出願・登録されているかを最初に見渡す
- ライセンス機会の探索（licensing-opportunity）や、MPP によるライセンス対象の優先順位付け（mpp-licensing-prioritisation）の背景のデータとして、特許とライセンスの地理的な空白を見る
- 政策立案（policy-making）で、必須医薬品の入手しやすさを特許の面から確かめる

一般の特許データベースとの違いは、製品（薬）を起点に、関係する特許出願とライセンスとデータ保護をまとめて見られる点にある。

## 使い方の例

（架空の例）ある国の保健省が、抗ウイルス薬の後発品を調達できるかを確かめたい。MedsPaL で薬の名前から製品を開き、その国の欄で特許出願の有無と状態、MPP のライセンスの対象地域に入っているかを確かめる。特許が残っていそうなら、出願番号を手がかりに Espacenet（espacenet）でファミリーと請求項を確かめ、最終の判断は現地の専門家の法的な分析に回す。

## 注意点

- 運営者自身が、完全で権威ある特許情報の源とみなすべきではないと明記している [S1]。ある時点の写しであり、侵害予防調査（fto-search）の代わりにはならない。各国での検索と法的な分析は利用者が別に行う [S1]
- 対象は、必須医薬品のリストに載る薬や MPP の優先の薬など、選ばれた製品に限られる [S1]。医薬品全体の網羅ではない
- 収録の数字は記事の時点で変わる。2025 年の公式ページの数字（208 製品・32,240 件）と 2026 年の記事の数字は異なるので、引用するときは時点を書く [S1][S2]
- 利用規約・データの再利用の条件は、本項では確かめていない（未検証）
