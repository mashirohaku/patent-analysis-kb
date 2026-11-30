---
id: hummon-doreian-1989
title: Hummon と Doreian 1989 主経路分析
title_en: "Connectivity in a citation network: The development of DNA theory"
type: 文献
stage: [分析, 解釈]
purpose: [研究開発, 政策, 経営戦略]
level: 応用
tags: [引用, 可視化, 統計]
origin: Norman P. Hummon・Patrick Doreian（1989）
related: [main-path-analysis, citation-analysis, technology-life-cycle, technology-convergence]
sources:
  - title: Hummon and Doreian, Connectivity in a citation network (Social Networks 11, 1989, 39-63) 全文 PDF（Garfield Library）
    url: https://garfield.library.upenn.edu/papers/hummondoreian1989.pdf
    accessed: 2026-11-29
  - title: Batagelj, Efficient Algorithms for Citation Network Analysis（arXiv cs/0309023）
    url: https://arxiv.org/abs/cs/0309023
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# Hummon と Doreian 1989 主経路分析

## 書誌

Norman P. Hummon・Patrick Doreian「Connectivity in a citation network: The development of DNA theory」。Social Networks 第 11 巻、39〜63 頁、1989 年 [S1]。PDF は Garfield Library が公開している [S1]。ただし PDF は文字として読み取れず、以下の内容の一部は後続の論文や解説による（未検証）。

## 何を示したか

論文や特許は、先行文献を引用することで「どれがどれの土台になったか」という向きのあるつながり（有向ネットワーク）をつくる。この論文は、そのつながりのどの部分が分野の発展の本筋かを、探索のアルゴリズムで決める方法を示した。題名のとおり、分析対象は DNA 理論の分野の引用ネットワークである（元データは Garfield らの 1964 年の整理）（未検証）。

考え方は、各つながり（弧）に「出発点から終点までの道筋が、その弧を何本通るか」という通過回数にもとづく重みを付け、重みの大きい弧を順につなげて 1 本の経路にする、というものである（主経路分析の要約による）（未検証）。後続の研究は、Hummon と Doreian が提案した弧の重みとして SPLC と SPNP を挙げ、その計算を弧の数に比例する時間で行うアルゴリズムを示した [S2]。

## 特許情報分析での使い道

特許の引用ネットワークに当てはめると、ある技術分野で「どの特許を経由して技術が発展してきたか」を 1 本の筋として取り出せる。具体例（架空）として、燃料電池の特許群 3,000 件の引用をたどれば、数十件の幹となる特許が浮かぶ。技術の発展を読む手法として主経路分析（main-path-analysis）の元になる文献で、引用分析（citation-analysis）の応用にあたる。

技術ライフサイクル（technology-life-cycle）の節目を、幹の特許から読む使い方もできる。また、幹が途中で分かれる箇所は、技術の融合や分岐（technology-convergence）の手がかりになる。

## 限界・その後

主経路は、引用が付与される慣行に左右される。特許では審査官が付ける引用が混じるため、発明者自身の意図を表すとは限らない（一般論）（未検証）。重みの定め方や探索の方法は複数あり、選び方で経路が変わる。2025 年の arXiv 論文は、主経路分析に理論的な裏付けが乏しいと指摘している（検索結果の要約のみで未確認）（未検証）。
