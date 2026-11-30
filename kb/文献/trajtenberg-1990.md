---
id: trajtenberg-1990
title: Trajtenberg 1990 被引用数で重み付けした特許件数
title_en: "A Penny for Your Quotes: Patent Citations and the Value of Innovations"
type: 文献
stage: [分析, 解釈]
purpose: [研究開発, 政策, 経営戦略]
level: 応用
tags: [引用, 価値評価, 統計]
origin: Manuel Trajtenberg（1990）
related: [forward-citations, citation-analysis, count-is-not-value, hall-jaffe-trajtenberg-2001, harhoff-1999]
sources:
  - title: RePEc（IDEAS）A Penny for Your Quotes 書誌と要旨
    url: https://ideas.repec.org/a/rje/randje/v21y1990ispringp172-187.html
    accessed: 2026-11-29
  - title: NBER Working Paper 2457 Patents, Citations and Innovations - Tracing the Links
    url: https://www.nber.org/papers/w2457
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# Trajtenberg 1990 被引用数で重み付けした特許件数

## 書誌

Manuel Trajtenberg「A Penny for Your Quotes: Patent Citations and the Value of Innovations」。RAND Journal of Economics 第 21 巻第 1 号（1990 年春）172〜187 頁 [S1]。全文は JSTOR などの購読が要る。前身は 1987 年 12 月の NBER ワーキングペーパー 2457「Patents, Citations and Innovations: Tracing the Links」で、同ペーパーの DOI は 10.3386/w2457 [S2]。

## 何を示したか

特許の件数をそのまま数えると、1 件ごとの価値の差が大きいため技術革新の成果を測り損ねる。この論文は、後から引用された回数で各特許に重みを付けた件数が、革新の価値の指標になると提案した [S1]。

検証の舞台は医療用の CT スキャナー（コンピュータ断層撮影装置）である。被引用数にもとづく指標は、この分野の社会的な価値を別に測った数字と強く結び付いていた [S1]。重みの付け方は被引用数に対して一直線ではなく、引用が増えるほど 1 回あたりの情報量が増える形（非線形で増加）だった [S1]。

一方で、重みを付けない単純な件数は、同じ時期の研究開発費とよく相関した。ただしこの関係は、同じ分野の中で年を追って見たときに現れ、分野どうしを横に並べると弱い、という指摘もある [S1]。また前身の論文では、重要な革新ほど後続の研究開発を呼び、その結果として後続の特許も生まれる点が示された [S2]。

## 特許情報分析での使い道

被引用数（forward-citations）を「特許の強さ」の目安として使う考え方の出発点にあたる文献である。実務では、出願人ランキング（applicant-ranking）の件数を被引用数で重み付けして、数の多さと中身の濃さを分けて見るときの根拠になる。具体例（架空）として、A 社が 100 件・平均被引用 2 回、B 社が 30 件・平均被引用 10 回なら、件数では A 社が上でも、重み付けでは B 社が上回る。

引用分析（citation-analysis）の入り口としても読める。件数は価値ではないという落とし穴（count-is-not-value）を、データで示した古典として位置付けられる。

## 限界・その後

CT スキャナーという 1 つの分野の検証であり、他の分野にそのまま当てはまるとは限らない。被引用数は公開から年数が経つほど増えるため、新しい特許は不利になる。審査での引用の付き方は国や時期でも異なる（出典は未確認のため一般論として述べる）（未検証）。

その後、全米の引用データを整備した研究（hall-jaffe-trajtenberg-2001）や、被引用数と特許の経済価値の関係を欧州の実データで調べた研究（harhoff-1999）が続いた。
