---
id: patenteb-2025
title: 'PatenTEB 2025 特許文書の埋め込みの評価基準'
title_en: 'PatenTEB: A Comprehensive Benchmark and Model Family for Patent Text Embedding'
type: 文献
stage: [母集団作成, 分析]
purpose: [知財実務, 研究開発, 事業開発]
level: 応用
tags: [機械学習, テキスト分析, 母集団]
origin: 'Ayaou・Cavallucci（2025、arXiv 2510.22264）'
related: [embedding-clustering, semantic-search, recall-precision, llm-patent-analysis]
sources:
  - title: 'PatenTEB: A Comprehensive Benchmark and Model Family for Patent Text Embedding（Ayaou, Cavallucci, arXiv 2510.22264, 2025）'
    url: https://arxiv.org/abs/2510.22264
    accessed: 2026-12-01
  - title: 'Benchmarking Patent Embeddings: A Multi-Task Evaluation of 22 Models（arXiv 2605.24297、取り下げ済み）'
    url: https://arxiv.org/abs/2605.24297
    accessed: 2026-12-01
verification: 確認済み
status: 現行
next_review: 2027-12-01
updated: 2026-12-01
relations: {}
---
# PatenTEB 2025 特許文書の埋め込みの評価基準

## 書誌

Iliass Ayaou・Denis Cavallucci による論文で、2025 年 10 月に arXiv に投稿された（arXiv 2510.22264）[S1]。特許の文章を数値のベクトル（埋め込み）に変える模型を、特許に特有の難しさに合わせて評価するための基準（ベンチマーク）と、その基準に合わせて学習させた模型の一群（patembed）を出している [S1]。

## 何を示したか

一般向けの埋め込みの評価基準では、特許ならではの難しさが測れていないという問題意識から始まる [S1]。PatenTEB は、検索・分類・言い換えの判定・クラスタリングの 4 種にわたる 15 の課題、合わせて約 206 万件の例で構成される [S1]。技術分野ごとに偏らないように訓練と評価のデータを分け、同じ分野の紛らわしい外れ例を意図して混ぜている点、そして請求項の一部のような短い断片から文書全体を探す「長さの違う組の照合」を体系的に含めている点が特徴である [S1]。

模型の一群 patembed は、6,700 万〜3 億 4,400 万の規模で、最大 4,096 トークン（文章の単位）までの長さを扱えるように、複数の課題を同時に学ばせて作られた [S1]。外部の評価でも、特許の要約のクラスタリング（BigPatentClustering.v2）で従来の最高値を上回ったと報告している [S1]。

手法の比較からは 2 つの教訓が出ている。複数の課題を同時に学ばせると、この評価基準での点数はわずかに下がるが、外の別のデータでの成績は上がる。特許の文章で事前に学習させた模型から始めると、どの課題でも安定して有利だった [S1]。

## 特許情報分析での使い道

- 概念検索・セマンティック検索（semantic-search）で使う埋め込みの模型を選ぶとき、「一般の評価基準で上位の模型」がそのまま特許に向くとは限らない、という判断の根拠になる。特許向けの評価課題で比べ直す
- 文書の埋め込みとクラスタリング（embedding-clustering）で分野の地図を作るとき、短い断片から全文を探すか、文書どうしを比べるかで、向く模型が変わりうることを意識する
- 埋め込みで集めた母集団の漏れと混入は、再現率と適合率（recall-precision）で別途確かめる。評価基準の点数は、自分の母集団での精度を保証しない

（架空の例）電池の正極材の母集団を、請求項の一節を問いにして意味の近さで広げるとき、汎用の埋め込みと特許向けの埋め込みの両方で上位 200 件を取り、人が 50 件ずつ抜き取って適合の割合を比べてから、どちらを使うか決める。

## 限界・その後

評価は公開の特許データでの点数であり、日本語の公報や特定の技術分野での成績は示していない。論文は arXiv への投稿の段階で、査読付きの掲載は本項では確かめていない。なお、2026 年 5 月に出た 22 の埋め込み模型を比べた別の論文は、2026 年 11 月に arXiv の運営によって品質基準を満たさないとして取り下げられており、引用には使わない [S2]。プレプリントは取り下げられることがあるため、根拠に使う前に掲載の状態を確かめる。
