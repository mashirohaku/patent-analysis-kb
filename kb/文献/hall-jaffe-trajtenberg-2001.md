---
id: hall-jaffe-trajtenberg-2001
title: NBER 特許引用データファイル（Hall・Jaffe・Trajtenberg 2001）
title_en: The NBER Patent Citation Data File
type: 文献
stage: [前処理, 分析]
purpose: [研究開発, 政策]
level: 応用
tags: [引用, データ整備, 統計, 価値評価]
origin: Bronwyn H. Hall・Adam B. Jaffe・Manuel Trajtenberg（2001）
related: [forward-citations, generality-originality, citation-analysis, trajtenberg-1990, patentsview]
sources:
  - title: NBER Working Paper 8498 The NBER Patent Citation Data File - Lessons, Insights and Methodological Tools
    url: https://www.nber.org/papers/w8498
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# NBER 特許引用データファイル（Hall・Jaffe・Trajtenberg 2001）

## 書誌

Bronwyn H. Hall、Adam B. Jaffe、Manuel Trajtenberg「The NBER Patent Citation Data File: Lessons, Insights and Methodological Tools」。NBER ワーキングペーパー 8498、2001 年 10 月 [S1]。データ本体は全米経済研究所（NBER）のサイトで公開された [S1]。

## 何を示したか

著者らは、約 10 年かけて作った米国特許のデータベースを、研究者が使いやすい形で公開した。約 300 万件の特許と約 1,600 万件の引用が入っている [S1]。論文では過去 30 年ほどの米国特許の動きを示し、引用から作る指標（引用が付くまでの遅れ、独創性、一般性、自己引用など）を紹介している [S1]。特許は 6 つの技術分野（コンピュータ・通信、医薬・医療、電気・電子、化学、機械、その他）に分けられ、指標の傾向が分野で違うと述べる [S1]。

最も実務に響くのは、被引用数をそのまま比べられないという指摘である。出願年が古いほど引用が貯まる時間が長く、期間の終わりに近い特許は引用がまだ付いていない（打ち切り）。また時代によって出願数も引用の付き方も変わる [S1]。対処として、同じ年・同じ分野のグループの平均被引用数で割って補正する方法（固定効果の考え方）と、計量経済学の推定で複数の影響を切り分ける方法が示された [S1]。

## 特許情報分析での使い道

被引用数（forward-citations）を使うときの標準的な補正の根拠になる。具体例（架空）として、2005 年出願の特許が被引用 8 回、2015 年出願の特許が被引用 4 回のとき、そのまま比べると前者が上に見える。同じ出願年・同じ分野の平均で割れば、年数の違いを外して比べられる。

一般性と独創性の指標（generality-originality）は、この文献が普及させた考え方である。引用分析（citation-analysis）で分野別に基準をそろえる理由の説明にも使える。

## 限界・その後

データは米国特許が対象で、公開された時点までの引用に限られる（収録期間の細かい範囲は本項では確かめていない）（未検証）。その後、米国特許の公式データを整備した PatentsView（patentsview）のような公的なデータセットが広く使われるようになり、引用の補正の考え方は現在の研究でも受け継がれている。
