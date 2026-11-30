---
id: family-aggregation
title: ファミリー単位への集約
title_en: Aggregating Patent Documents to Family Level
type: 分析手法
stage: [前処理]
purpose: [経営戦略, 研究開発, 知財実務, 政策]
level: 実務
tags: [データ整備, 統計, 国際出願, 出願動向]
origin: 特許統計の標準的な前処理。欧州特許庁（EPO）の DOCDB 単純ファミリーと INPADOC 拡張ファミリーの定義に基づく
related: [family-double-counting, family-analysis, family-size, filing-trend, date-basis-selection, patstat, epo-4ir-2020, epo-iea-batteries-2020, epo-iea-hydrogen-2023, epo-plastics-2021, wipo-genai-landscape-2024, wipo-world-ip-indicators]
sources:
  - title: WIPO Patent Analytics Handbook, Chapter 4 Counting Patent Data
    url: https://wipo-analytics.github.io/handbook/patents.html
    accessed: 2026-11-30
  - title: EPO DOCDB simple patent family
    url: https://www.epo.org/en/searching-for-patents/helpful-resources/first-time-here/patent-families/docdb
    accessed: 2026-11-30
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-30
relations:
  precedes: [family-analysis, family-size, filing-trend]
  complements: [date-basis-selection]
  limited_by: [family-double-counting]
  demonstrated_by: [epo-4ir-2020, epo-iea-batteries-2020, epo-iea-hydrogen-2023, epo-plastics-2021, wipo-genai-landscape-2024, wipo-world-ip-indicators]
method:
  questions: [この母集団に発明はいくつあるか, 公報単位の表をファミリー単位の表にどう直すか, ファミリーの定義を変えると件数はどれだけ動くか]
  input:
    required: [公報ごとのファミリーの識別子（単純か拡張か）, 公報番号と種別コード]
    optional: [優先権の番号と日付, 出願人, 分類, 出願先の国]
  output: [1 ファミリー 1 行の集約表, 集約前後の件数の対照, ファミリーとメンバー公報の対応表]
  suitable_for: [発明の数での出願人や国の比較, 年次推移の前の数え方の統一, 国の数やファミリーサイズを出す下ごしらえ]
  unsuitable_for: [各国の特許庁の業務量や審査の動きを見ること, 1 件ごとの権利範囲や国ごとの権利の状態の判断]
  quality_checks: [集約前後の件数の比を記録したか, メンバー数が極端に多いファミリーを抜き出して中身を見る, 代表の値（日付・出願人・分類）の取り方を記録したか, 母集団の外にあるメンバーを取り込んだか確かめる]
  human_judgment: [単純ファミリーと拡張ファミリーのどちらを使うか, 代表の出願人・分類の決め方, 母集団の外のメンバーを足すかどうか]
---
# ファミリー単位への集約

## 概要

検索で集めた公報の一覧を、同じ発明のまとまり（パテントファミリー）ごとに 1 行へまとめ直す前処理である。公報は国ごと・段階ごと（公開・登録・再公開）に別々に出るため、そのまま数えると発明の数ではなく書類の数になる。集約は、出願人の比較や年次推移の前に、数える単位を「発明」に揃える作業にあたる。

## 使う場面

- 海外出願の多い企業と少ない企業を、発明の数で比べたいとき
- 年次推移やランキングを出す前に、数え方を統一しておきたいとき
- ファミリーごとの出願先の国やファミリーサイズを出す下ごしらえとして

## 進め方

1. ファミリーの定義を決める。EPO の DOCDB 単純ファミリーは、優先権がまったく同じ出願を束ねる。ここで数える優先権は、パリ条約の優先権を主張した最初の出願、米国の仮出願、米国の一部継続出願に限られ、継続出願と分割出願は親と同じファミリーに入れる [S2]。INPADOC 拡張ファミリーは、優先権のつながりを鎖のようにたどって広く束ねる [S1]。
2. 公報ごとにファミリーの識別子を付ける。統計用データベース（PATSTAT）や DOCDB の一括データには識別子が入っている [S2]。
3. ファミリーごとに代表の値を決める。日付は最先の優先日、出願人と分類はメンバー全体の和集合か最初の出願のもの、といった規則を決めて記録する。最先の優先日は、優先権が複数あると一覧の先頭とは限らないため、日付で並べ替えて取る [S1]。
4. 1 ファミリー 1 行の表を作り、元の公報との対応表も残す。
5. 集約前後の件数を並べ、比の大きいファミリーの中身を確かめる。

## 具体例

WIPO の手引きは、ドローンの母集団で、INPADOC ファミリーのメンバー公報が 49,508 件ある一方、最先の優先権は 9,358 件にまとまると示している [S1]。PATSTAT 全体でも、1999 年の INPADOC ファミリーは 205,222 件なのに、そのメンバーは 1,106,929 件ある [S1]。数える単位を書かずに比べると、5 倍前後の差がそのまま結論の差になる。

（架空の例）A 社の公報 600 件をファミリー単位にすると 150 件、B 社の 300 件は 250 件になった。公報単位では A 社が 2 倍だが、発明の数では B 社が上回る。

## 読み方と限界

- 定義で件数が変わる。手引きが紹介する PATSTAT の分析では、INPADOC ファミリーは DOCDB 単純ファミリーより一貫して大きく、つながりの 95% 超はパリ条約の優先権によるとされる [S1]。報告には使った定義を書く。
- 拡張ファミリーは、関連の薄い出願まで束ねて 1 件にしてしまうことがある。メンバーが 1,000 件を超える公報とつながる例もある [S1]。
- 母集団の外にあるメンバー（検索に掛からなかった他国の公報）を取り込むかで、出願先の国の数が変わる。
- 集約は、各国の特許庁の業務量を見る目的には向かない。その場合は出願単位で数える。

## 関連

数え方を誤る落とし穴そのものは family-double-counting、集約した表で国別の戦略を読むのは family-analysis、ファミリーの大きさを指標にしたのは family-size。代表の日付をどれにするかは date-basis-selection で決める。
