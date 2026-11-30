---
id: espacenet
title: Espacenet
title_en: Espacenet
type: データソース
stage: [母集団作成, 分析]
purpose: [知財実務, 研究開発, 事業開発]
level: 入門
tags: [母集団, 特許分類, 国際出願, 権利情報]
origin: 欧州特許庁（EPO）（1998 年開始）
related: [cpc, patent-family-search, prior-art-search, global-dossier, patentscope]
sources:
  - title: EPO Espacenet（欧州特許庁の公式紹介ページ）
    url: https://www.epo.org/en/searching-for-patents/technical/espacenet
    accessed: 2026-11-29
  - title: Espacenet（Wikipedia。開始年と機能の沿革の補助として使用）
    url: https://en.wikipedia.org/wiki/Espacenet
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# Espacenet

## 概要

Espacenet は、欧州特許庁（EPO）が提供する特許検索サービスである。公式の紹介では、1782 年から現在までの特許文献が 1 億 5,000 万件以上収録され、毎日更新され、無料で 24 時間利用できるとされる [S1]。EPO が 1998 年に始めたサービスで、当初は esp@cenet と書いた [S2]。

世界を広くカバーするのが特徴で、日本・米国・中国・韓国・欧州などの公報を同じ画面で検索できる。収録の国ごとの範囲や古い年代の抜けは国によって異なるため、細かい範囲は公式の収録表で確かめる（未検証）。

## できること

公式の紹介にある主な機能は次のとおりである [S1]。

- 特許文献の検索と閲覧
- 機械翻訳（Patent Translate）。2012 年に始まった無料の翻訳で、英語と 31 言語の間で訳せる [S2]
- 共通特許分類（CPC: Cooperative Patent Classification）による分類検索
- グローバル・ドシエ（Global Dossier）による審査経過書類の閲覧。対象庁は CIPO、CNIPA、EPO、JPO、KIPO、USPTO、WIPO [S1]
- 共通引用文献データ（CCD: Common Citation Document）による、五大特許庁（IP5）の引用文献データへの一括アクセス [S1]

データの面では、同じ発明を束ねるパテントファミリー（DOCDB 簡易ファミリー、INPADOC 拡張ファミリー）や法的事象のデータが使える（公式ページのメニューで確認）[S1]。ファミリーの考え方は、パテントファミリー調査（patent-family-search）の項目で扱う。

## 使いどころ

海外の公報を横断して調べるときの第一候補になる。たとえば、日本の競合が出した特許について、同じ発明が米国・欧州・中国で出願されているかを、ファミリー情報から確かめられる。分類は CPC（cpc）で絞れるため、キーワードの言語が異なる国の特許でも、技術分野をそろえた母集団を作りやすい。

日本語だけでよいなら J-PlatPat（j-platpat）で足りるが、国をまたぐ調査では Espacenet のほうが向く。検索式の組み方や使える項目は、画面ごとの検索ヘルプに沿う。

## 使い方の例

1. 検索画面で、発明者や出願人の名前、キーワード、CPC の記号を組み合わせて検索する。
2. 結果から公報を開き、ファミリーの一覧と法的事象を確かめる。
3. 外国語の公報は、機械翻訳で内容をつかむ。

## 注意点

- 画面からの一括取得や自動検索（ロボット）は想定されておらず、そのようなアクセスは拒否される。自動取得には Open Patent Services（OPS）の利用が案内されている [S1]。
- 機械翻訳は、技術用語の訳に誤りが出ることがある。権利範囲の判断には、原文と公式の翻訳を使う（未検証）。
- 国によって、収録の遅れや書誌データだけで全文が無い文献がある（未検証）。
