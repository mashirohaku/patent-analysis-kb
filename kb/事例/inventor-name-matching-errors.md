---
id: inventor-name-matching-errors
title: '名前の突き合わせの方法しだいで発明者の特許の束に誤りが残る（Raffo・Lhuillery 2009）'
title_en: 'Name-Matching Heuristics Leave Errors in Inventor Patent Portfolios (Raffo and Lhuillery 2009)'
type: 事例
stage: [前処理, 分析]
purpose: [研究開発, 政策, 投資・提携]
level: 実務
tags: [失敗事例, データ整備, 品質管理, 統計]
origin: 'Raffo・Lhuillery（2009 年、Research Policy）'
related: [applicant-name-normalization, inventor-analysis, failure-applicant-normalization, recall-precision, applicant-change, patstat]
sources:
  - title: 'Raffo, Lhuillery, How to play the "Names Game": Patent retrieval comparing different heuristics, Research Policy 38(10), 1617-1627（2009 年、DOI 10.1016/j.respol.2009.08.001、要旨）'
    url: https://econpapers.repec.org/RePEc:eee:respol:v:38:y:2009:i:10:p:1617-1627
    accessed: 2026-12-06
verification: 確認済み
status: 現行
next_review: 2027-12-06
updated: 2026-12-06
relations: {}
---
# 名前の突き合わせの方法しだいで発明者の特許の束に誤りが残る（Raffo・Lhuillery 2009）

## 概要

発明者や企業ごとに特許を束ねる作業（名寄せ）は、多くの分析の土台だが、その品質はほとんど確かめられてこなかった。Raffo・Lhuillery（2009）は、欧州特許庁の世界特許統計データベース（PATSTAT）から発明者の特許を自動で拾い出すいくつかの方法を比べ、よく使われる方法には無視できない誤りが残ることを示した [S1]。

## 背景

特許の統計は、研究者・統計の担当者・政策の担当者が技術革新を調べる主な資料である [S1]。著者らは、多くの分析が発明者や企業の特許の束を、方法の品質を問わないまま、ばらばらの方法で作っていると指摘した [S1]。

## 特許情報の使い方

誤りが起きる工程は前処理（名寄せ）である。名前の表記の一致や単純な規則だけで束ねると、同じ名前の別人を混ぜる誤り（適合率の低下）と、表記の違う同じ人を落とす誤り（再現率の低下）が起きる。束ねた結果は、発明者ごとの件数や、それを使った計量の分析の入力になるため、誤りが結論まで運ばれる。

（架空の例）「J. Smith」という表記で束ねると、別の会社の別の発明者の特許が 1 人にまとまり、その人が多作の発明者に見える。反対に「Jean-Pierre Martin」と「J.P. Martin」を別人として扱うと、1 人の発明者の件数が半分に見える。

防ぐには、使った突き合わせの方法を記録し、正解の分かる少数の人や会社で再現率と適合率を測ってから使う（推測。著者らは、名寄せを行う人と、名寄せに基づく結果を評価する人に向けた指針を示している [S1]）。

## 結果

著者らが提案した方法は、通常の誤りを 50% 減らした [S1]。著者らはこの結果から、よく使われる突き合わせの手順に基づく統計の指標や計量の結果の信頼性に疑いがあるとした [S1]。指針は、研究者、技術移転機関、企業、ベンチャーキャピタル、政策の担当者に向けて書かれている [S1]。

## 学び

- 名寄せの方法で、発明者や企業ごとの件数は変わる。方法と、その精度の確かめ方を記録する（applicant-name-normalization、recall-precision）。
- 発明者の分析（inventor-analysis）では、同名の別人と表記のゆれの両方を抜き取りで確かめる。実務家の記事に見る名寄せの漏れ（failure-applicant-normalization）も同じ構図である。
- 企業単位で束ねるときは、名前の表記に加えて、譲渡・合併による出願人の変化も束を崩す（applicant-change）。

## 注意

本項は要旨にもとづく。比べた方法ごとの再現率・適合率の数字と、指標がどれだけ変わったかの実例は、本文を確かめていないため書いていない。誤りを 50% 減らすという数字は著者らのデータと方法での比較であり、ほかのデータにそのまま当てはまるとは限らない。
