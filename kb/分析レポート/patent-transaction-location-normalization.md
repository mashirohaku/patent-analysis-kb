---
id: patent-transaction-location-normalization
title: 米国の特許の取引情報の所在地を、自然言語処理と知識グラフでそろえる
title_en: "Leveraging NLP and web knowledge graphs to harmonize locations: A case study on US patent transactions"
type: 分析レポート
stage: [前処理]
purpose: [投資・提携, 政策, 知財実務]
level: 応用
tags: [データ整備, テキスト分析, 機械学習, 権利情報, 米国]
origin: Grazia Sveva Ascione・Andrea Vezzulli（2024、World Patent Information）
related: [bibliographic-data-cleansing, applicant-name-normalization, applicant-change, uspto-open-data, patentsview, licensing-opportunity]
sources:
  - title: Ascione, G. S., Vezzulli, A. (2024) Leveraging NLP and web knowledge graphs to harmonize locations - A case study on US patent transactions. World Patent Information, 79, 102320（DOI のページ）
    url: https://doi.org/10.1016/j.wpi.2024.102320
    accessed: 2026-12-02
  - title: 同論文の書誌・著者の所属・キーワード（OpenAlex）
    url: https://api.openalex.org/works/doi:10.1016/j.wpi.2024.102320
    accessed: 2026-12-02
  - title: 同論文の書誌（Crossref）
    url: https://api.crossref.org/works/10.1016/j.wpi.2024.102320
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations: {}
---
# 米国の特許の取引情報の所在地を、自然言語処理と知識グラフでそろえる

## 基本情報

イタリアとフランスの大学に所属する研究者による学術論文で、World Patent Information 誌の第 79 巻（論文番号 102320、2024 年 12 月号）に載った [S1][S3]。著者は Grazia Sveva Ascione（インスブリア大学。ボルドー大学・フランス国立科学研究センターの研究室にも所属）と Andrea Vezzulli（インスブリア大学）で、どちらも大学の研究者である [S2]。対象は米国特許商標庁（USPTO: United States Patent and Trademark Office）に記録された特許の取引（譲渡など）で、英語の論文である。本文は出版社のサイトにあり、無料では読めない [S2]。要旨も出版社のページが開けず、以下の手順と数値は、検索エンジンが表示した大学リポジトリの要旨の抜粋による（未検証）。

## 問い

特許の譲渡の記録には、譲り受けた人・会社の所在地が文字列で書かれている。ところが、同じ都市でも綴り・略記・州名の有無・郵便番号の混入などで書き方がばらばらで、そのままでは「どの地域からどの地域へ特許が動いたか」を数えられない。この論文は、手作業に頼らず、大量の所在地の表記を 1 つの正しい地名にそろえられるか、という前処理の問いに答えようとした。キーワードには特許の取引・特許の市場が挙がっており、特許の売買の地理を調べる研究の土台を作る狙いである [S2]。

## 母集団と手法

母集団は、2005〜2022 年の USPTO の特許の取引の記録に出てくる所在地の文字列で、重複を除いて 63,838 件あったとされる（未検証）。手順は 4 段とされる（未検証）。

1. 前処理: 記号や大文字・小文字、余分な語をそろえる
2. 意味のまとまり（セマンティック・クラスタリング）: 自然言語処理（NLP: Natural Language Processing）で、書き方は違うが同じ場所を指す表記をまとめる（OpenAlex のキーワードにも semantic clustering が挙がる [S2]）
3. ウェブの知識グラフの利用: 検索エンジンが持つ、地名などの実体とその関係を結んだデータベース（知識グラフ）に問い合わせ、まとまりごとの正しい地名の候補を得る
4. API による統一: 地名を返すサービスのプログラム向けの窓口（API: Application Programming Interface）で、最終的な地名にそろえる

## 主な結果

- 63,838 件あった所在地の表記を半分以下にまとめられたとされる（未検証）。
- まとめた結果の正しさは約 92% と報告されている（未検証）。
- 著者らは、この手順を特許の取引のほか、出願人や発明者の所在地など他の書誌データの整備にも使えると位置づけている（未検証）。

## 手法として学べること

まねできる点は 2 つある。第 1 に、名寄せを「文字の近さ」だけでなく「外部の知識で答え合わせする」段を足して行う点である。たとえば（架空の例）「Mtn View, CA」「Mountain View California 94043」「MOUNTAIN-VIEW」は文字列の近さだけでは同じと決めにくいが、知識グラフに問い合わせると同じ市に行き着く。出願人の名寄せでも、同じ考え方で企業の公式の情報と照らし合わせられる。第 2 に、正しさを数字で示している点である。前処理の質は結論を左右するのに報告書で省かれやすく、抜き取りで正解率を測って書くやり方は見習える。

限界もある。検索エンジンの知識グラフや外部の API は中身が変わるため、同じ手順でも時期によって結果が変わりうる。再現性を保つには、問い合わせた日付と返ってきた結果を保存しておく必要がある。また、所在地がそろっても、取引の記録が譲渡のすべてを映すとは限らない。登録されない取引や、子会社の間の名義の移し替えも混ざるため、件数を「特許の市場の大きさ」と読むときは注意が要る。
