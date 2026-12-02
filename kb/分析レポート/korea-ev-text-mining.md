---
id: korea-ev-text-mining
title: 韓国の電気自動車関連 8 社の要約のテキストマイニングとクラスタ
title_en: Technology Clusters Exploration for Patent Portfolio through Patent Abstract Analysis
type: 分析レポート
stage: [前処理, 分析, 解釈]
purpose: [研究開発, 経営戦略, 事業開発]
level: 応用
tags: [テキスト分析, 機械学習, 競合分析, 可視化, 韓国]
origin: Gabjo Kim・Joonhyuck Lee・Dongsik Jang・Sangsung Park（韓国知識財産戦略院・高麗大学校）（2016）
related: [text-mining, embedding-clustering, topic-modeling, competitor-benchmarking, rd-theme-selection, patent-vs-business-reality, uspto-open-data]
sources:
  - title: "Kim, Lee, Jang, Park (2016) Technology Clusters Exploration for Patent Portfolio through Patent Abstract Analysis. Sustainability 8(12), 1252"
    url: https://doi.org/10.3390/su8121252
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations: {}
---
# 韓国の電気自動車関連 8 社の要約のテキストマイニングとクラスタ

## 基本情報

韓国の電気自動車の分野で米国特許を持つ 8 社について、特許の要約の語から各社の技術のまとまり（クラスタ）を取り出した論文である [S1]。著者は韓国知識財産戦略院の Gabjo Kim、高麗大学校（Korea University）産業経営工学科の Joonhyuck Lee と Dongsik Jang、同大学校の技術経営大学院の Sangsung Park（責任著者）[S1]。2016 年 12 月に、誰でも読める学術誌 Sustainability の第 8 巻 12 号に英語で載った [S1]。

## 問い

電気自動車の産業に入ろうとする会社が、競合の研究開発の重点と手薄な所を知るにはどうすればよいか。著者らは、クラスタの数を前もって決めずに各社の特許を技術のまとまりに分け、まとまりごとの中身を語の重みで名づける方法を示し、参入の戦略の材料にすることを狙った [S1]。

## 母集団と手法

米国特許商標庁（USPTO）のデータから 2001〜2013 年の特許を集め、米国特許を 10 件より多く持つ韓国の会社を主要な会社とみなした [S1]。対象は Hyundai（273 件）、Kia（62 件）、LG（38 件）、Mando（31 件）、Samsung（20 件）、LSIS（15 件）、Halla（13 件）、SK（11 件）の 8 社、計 463 件である [S1]。検索式や分類記号は論文に書かれていない。

手順は 4 段である。①要約から記号と不要語を除き、小文字にそろえて、特許×語の表を作る。②文書どうしの距離を多次元尺度構成法（MDS）で 2 次元に落とす。③クラスタの数を自動で決める親和性伝播法（AP: Affinity Propagation）でまとめる。④まとまりごとに語の重み（TF-IDF: Term Frequency–Inverse Document Frequency）の上位 10 語を出し、専門家が技術名を付ける [S1]。結果は会社ごとの 2 次元の散布図で示した。

## 主な結果

- クラスタの数は Hyundai が 19、Kia が 8、LG が 7、Mando と Samsung が 5、LSIS・Halla・SK が 3 で、計 53 だった [S1]。
- Hyundai は多区画の空調が最大（13.92%）で、仮想の運転システムや車内の操作装置が続いた。ヒートポンプ（1.10%）や電動コンプレッサー（1.83%）は手薄だった [S1]。
- LG と SK は電池の監視・電池モジュールなど電池側、Mando はステアリングやブレーキ、Halla は空調と電池の冷却に集中していた [S1]。
- 業界の動向の報告書と比べると、電池・モーター・空調などで各社の重点がおおむね合った。合わない所は、特許から事業化までの時間差と、特許が完成品より部品を書くことによると著者らは見ている [S1]。

## 手法として学べること

まねできる点は、会社ごとに別々にクラスタを作り、まとまりの大きさの比率で「厚い所と薄い所」を示す見せ方である。たとえば自社が空調に強い部品会社なら、競合のクラスタの中で空調が手薄な会社を提携や販売の相手の候補として挙げられる。クラスタの数を自動で決める手法を使うと、分析者の思い込みで数を決めずに済む（テキストマイニング（text-mining）・クラスタリングの応用）。

限界もある。AP はパラメータの設定で結果が変わり、まとまりの名づけは結局専門家の判断に頼る [S1]。件数が 11〜15 件の会社ではクラスタが 3 つしかできず、比率の比較は粗い。論文の中にも、比率と件数が合わない所が 2 か所ある（Halla の空調の比率と、LSIS の件数）[S1]。米国特許だけの母集団なので、韓国国内の出願の重点は映らない。
