---
id: application-vs-grant
title: 出願と権利の取り違え
title_en: Confusing Patent Applications with Granted Patents
type: 落とし穴
stage: [母集団作成, 分析, 解釈]
purpose: [経営戦略, 知財実務, 投資・提携]
level: 入門
tags: [権利情報, 審査, 統計]
origin: WIPO 特許分析マニュアル（公報の種別コードの注意）
related: [grant-rate, legal-status-search, patent-renewal, count-is-not-value, fto-search]
sources:
  - title: WIPO Patent Analytics Manual, Chapter 5 Datafields
    url: https://wipo-analytics.github.io/manual/datafields.html
    accessed: 2026-11-29
  - title: WIPO Patent Analytics Handbook, Chapter 1 Introduction
    url: https://wipo-analytics.github.io/handbook/introduction.html
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# 出願と権利の取り違え

## 何が起きるか

特許の公報には、審査を経ていない公開段階のものと、審査を通って権利になったものが混ざります。これを区別せずに「特許」として数えると、他社が実際に持っている権利の量を過大に見たり、侵害の恐れのない出願中の案件を脅威と読んだりします。逆に、登録だけを見ると、直近の動きを見落とします。

## なぜ起きるか

公報の種別は、種別コード（kind code）で見分けられます。目安として A は出願、B は登録を表しますが、WIPO のマニュアルはこれが完全ではないと注意しています。コードの使い方は特許庁や年代で違い、米国は 2001 年より前は登録だけを公開していたため、そのデータは調整が要ります [S1]。さらに、出願日や優先日は、公開されて初めて見えるため、公開日ベースの推移は実際の活動から 2〜3 年遅れます [S1]。

出願が権利になる割合も、国や分野で違います。拒絶や取り下げ、権利の放棄・失効で消えるものがあり、権利の有無は後から変わります（国別の割合は未検証）。

## 具体例

（架空の例）競合 X 社の技術を調べて、公報 200 件がヒットしたとします。そのうち登録されたのは 60 件、残りは審査中・拒絶・取り下げでした。200 件すべてを「X 社の特許」として脅威を評価すると、実際に権利行使されうる範囲を 3 倍以上に見積もります。一方、新規参入の分野の動向を見るなら、登録だけだと 2 年前までの姿しか映りません。

## 防ぎ方

- 目的に応じて単位を決める。技術の動向なら出願（公開）ベース、権利の脅威や強さなら登録かつ存続中のものだけ
- 種別コードだけで決めず、各国の法的状態（登録・拒絶・失効など）を確かめる
- 国によって公報の出し方が違うので、国ごとに種別コードの意味を確認する
- 再公開など、特許庁の事務的な公報は数えない [S1]
- 分析結果には「出願／登録」「確認した日」を書く

## 関連

特許査定率（grant-rate）、権利状況調査（legal-status-search）、権利維持年数と維持率（patent-renewal）、件数は価値ではない（count-is-not-value）を参照。侵害予防調査・FTO（fto-search）では、権利の存続を確かめることが必須になる。
