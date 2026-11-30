---
id: macro-semi-micro
title: マクロ・セミマクロ・ミクロの 3 段の分析
title_en: Macro, Semi-macro and Micro Analysis
type: 考え方
stage: [分析, 解釈]
purpose: [経営戦略, 事業開発, 研究開発, 知財実務]
level: 実務
tags: [出願動向, 可視化, 競合分析, 経営判断]
origin: 特許情報分析の実務で使われる整理（出典で用語の定義は未確認）
related: [patent-information-nature, quantitative-qualitative, filing-trend, claim-analysis, population-determines-conclusion]
sources:
  - title: WIPO, Patent Analytics（公式サイト）
    url: https://www.wipo.int/en/web/patent-analytics
    accessed: 2026-11-29
  - title: WIPO, Guidelines for Preparing Patent Landscape Reports（公式の出版物ページ）
    url: https://www.wipo.int/publications/en/details.jsp?id=3938
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# マクロ・セミマクロ・ミクロの 3 段の分析

## 要点

特許の分析は、見る粒度で 3 段に分けると進めやすい。マクロは分野全体や国全体の動き、セミマクロは企業や技術テーマといった中間の単位、ミクロは 1 件ごとの公報の読み込みである。広く見てから絞り、絞った先を深く読む順で進める。

「セミマクロ」という呼び方は実務での通称で、公的機関の資料で同じ定義が確認できたわけではない。各段の境目も分析者によって少し違う（未検証）。ここでは次の使い分けを提案する。

## なぜ大事か

粒度を決めずに進めると、2 つの失敗が起きる。全体の件数推移だけで結論を出し、個々の特許が何を守っているか確かめない失敗と、数件の特許を精読して全体の傾向と取り違える失敗である。WIPO は特許ランドスケープ報告書を、ある技術分野の出願の動きの全体像を示すものと位置づけ、技術動向の把握から法的状態の確認まで用途を挙げている [S1][S2]。全体像と個別の確認を行き来する設計が、報告の信頼性を支える。

## 具体例

（架空の例）自動運転用センサーの分野を調べる場合。

- マクロ: 過去 10 年の出願件数の推移と、日米欧中韓の出願国の内訳を見る。件数が伸びている年と国が分かる。
- セミマクロ: 出願人別の件数と、技術テーマ別（光学式・電波式など）の件数を掛け合わせる。どの企業がどのテーマに偏っているかが分かる。
- ミクロ: 偏りの目立つ企業の中核とみられる十数件について、請求項と明細書を読み、本当に競合する構成かを確かめる。

マクロだけで終えると「どの国で伸びたか」までしか言えない。ミクロまで降りると、「その伸びが自社の製品に関係するか」を答えられる。

## 実践のしかた

- 先にマクロで分野の骨格をつかみ、目的に関係する部分だけをセミマクロで切り出す。
- ミクロに回す件数は、読める量（数十件が目安）まで絞る。絞り方（上位の出願人、被引用の多い特許など）を記録する。
- ミクロで見つけた事実が、マクロの傾向と食い違えば、母集団の作り方（population-determines-conclusion）に戻って疑う。
- 報告では、各段の結論に「どの段の根拠か」を付ける。

## 関連

数を読む手法と中身を読む手法の組み合わせは quantitative-qualitative、3 つの情報の顔は patent-information-nature を参照。
