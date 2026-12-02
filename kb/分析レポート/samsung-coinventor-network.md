---
id: samsung-coinventor-network
title: Samsung Electronics の共同発明者ネットワーク
title_en: "Investigation of Strategic Changes Using Patent Co-Inventor Network Analysis: The Case of Samsung Electronics"
type: 分析レポート
stage: [分析, 解釈]
purpose: [経営戦略, 研究開発]
level: 応用
tags: [競合分析, 特許分類, 研究開発, 統計, 韓国]
origin: Sungchul Choi・Hyunseok Park（嘉泉大学校・漢陽大学校）（2016）
related: [inventor-analysis, co-applicant-network, talent-scouting, competitor-strategy-workflow, uspto-open-data, publication-lag, applicant-name-normalization]
sources:
  - title: "Choi, Park (2016) Investigation of Strategic Changes Using Patent Co-Inventor Network Analysis: The Case of Samsung Electronics. Sustainability 8(12), 1315"
    url: https://doi.org/10.3390/su8121315
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations: {}
---
# Samsung Electronics の共同発明者ネットワーク

## 基本情報

韓国の研究者 2 人が、Samsung Electronics の米国特許の発明者のつながりから、会社の戦略の変化を読み取ろうとした論文である [S1]。著者は嘉泉大学校（Gachon University）産業経営工学科の Sungchul Choi と、漢陽大学校（Hanyang University）情報システム学科の Hyunseok Park（責任著者）[S1]。2016 年 12 月に、誰でも読める学術誌 Sustainability の第 8 巻 12 号に英語で載った [S1]。

## 問い

特許の件数は技術の力の指標としては弱く、戦略の変化までは映さない。著者らは、会社がどの技術に研究開発の人と力を割いているかが戦略を表すと考え、「共同発明者のネットワークで研究開発の中心にいる人を見つければ、戦略の移り変わりが読めるのではないか」と問うた [S1]。事例として、半導体からスマートフォンへ重心を移した Samsung を選んでいる [S1]。

## 母集団と手法

米国特許商標庁（USPTO）のデータから、出願人名が Samsung の特許を集め、共同出願の特許も加えた [S1]。登録特許（2010〜2014 年に公開）と公開出願（2010〜2014 年に出願）を分けて扱い、登録特許はいまの事業、出願は将来の方向を表すとみなした。出願から登録まで 1.5〜2.5 年、事業化まで約 6 年かかることを根拠にしている [S1]。件数は登録特許 18,045 件（発明者 11,975 人）、出願 19,877 件（発明者 13,348 人）である [S1]。

ネットワークは、発明者を点、同じ特許に名を連ねた 2 人を線で結んで作った。指標は 2 つで、共同発明の相手の数（次数中心性）と、ほかの発明者どうしを結ぶ最短の道の上にどれだけいるか（媒介中心性）である [S1]。媒介中心性の高い人を研究開発のまとめ役とみなし、その人の特許の国際特許分類（IPC）と、ウェブで調べた役職を手がかりに読み解いた。統計モデルは使わず、記述的な集計である [S1]。

## 主な結果

- 登録特許のネットワークは、点 11,975・線 49,291 で、密度は 0.0002 と低い。著者らは事業部どうしのつながりが弱いためと見ている [S1]。
- 登録特許で発明者の多い IPC の上位 20 のうち約 10 がメモリ・システム LSI・発光ダイオード（LED）に関わり、媒介中心性の高い人も半導体の分野が多かった [S1]。
- 出願では上位の IPC がスマートフォン・テレビ・ユーザーインターフェースへ移った。無線のチャネルの割り当て（H04W72/04）に 3,352 人、タッチ入力などのユーザーインターフェース（G06F3/041）に 2,796 人が関わっていた [S1]。
- 媒介中心性の高い人は、登録特許では役員や上級の研究者が多かった [S1]。

## 手法として学べること

まねできる点は 2 つある。第 1 に、件数ではなく「人の配置」を見る視点である。たとえば、ある分野の出願件数が横ばいでも、まとめ役の発明者が別の分野へ移っていれば、重心が動き始めていると読める（発明者分析（inventor-analysis）の応用）。第 2 に、登録特許と出願を分け、いまと将来を比べる構成である。

限界は著者ら自身が挙げている。同じ名前や綴りの揺れで中心性がゆがむため、発明者の名寄せが要る。1 社だけの分析で、他社との比較がない。出願は公開の遅れで最近の分が欠けやすい（出願から公開までの空白）。媒介中心性をまとめ役とみなす解釈は、ウェブでの確認に頼っている [S1]。人事の推測に踏み込む使い方は、個人の扱いに注意が要る。
