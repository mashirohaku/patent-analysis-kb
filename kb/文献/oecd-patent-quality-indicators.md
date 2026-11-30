---
id: oecd-patent-quality-indicators
title: OECD 特許の質の指標
title_en: Measuring Patent Quality - Indicators of Technological and Economic Value
type: 文献
stage: [分析, 解釈]
purpose: [政策, 知財実務, 研究開発]
level: 応用
tags: [価値評価, 統計, 引用, 品質管理]
origin: Squicciarini・Dernis・Criscuolo（OECD、2013 年）
related: [forward-citations, family-size, claim-count, generality-originality, radicalness, count-is-not-value]
sources:
  - title: Measuring Patent Quality - Indicators of Technological and Economic Value（OECD 科学技術産業ワーキングペーパー 2013/3、RePEc の書誌ページ）
    url: https://ideas.repec.org/p/oec/stiaaa/2013-3-en.html
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# OECD 特許の質の指標

## 書誌

Mariagrazia Squicciarini、Hélène Dernis、Chiara Criscuolo（いずれも経済協力開発機構（OECD）の所属）による 2013 年の論文。題は「特許の質の測定: 技術的・経済的価値の指標」。OECD 科学技術産業ワーキングペーパー 2013/3 として OECD Publishing から出た [S1]。OECD の公式ページは本調査では開けず、書誌は RePEc の登録情報で確かめた。

## 何を示したか

この論文は、特許された発明の技術的・経済的な価値と、その後の技術発展への影響を測るための、幅広い指標群を提案した。指標は最近の研究に基づき、特許文書に書かれた情報だけから作れる [S1]。大きな特徴は二つある。一つは、指標を「出願年×技術分野」のコホート（同じ年・同じ分野の特許の集団）の中で計算する点で、時間の経過や分野の違いによる偏りをならす狙いがある [S1]。もう一つは、どの特許にも同じ方法で作れるため、国や時期をまたいで比べられる点である [S1]。

著者らは欧州特許庁（EPO）の特許で統計を示し、指標の感度の検証も行った。ほかの知財庁が同じ指標を計算できるよう、SQL のプログラムコードも添えている。1978 年から 2012 年までに公開された EPO 特許の指標データは、請求に応じて提供されるとされる [S1]。

指標の中身は、被引用数・引用数・ファミリーの大きさ・請求項の数・一般性と独創性・急進性などの組み合わせだと理解している（未検証。今回確かめた書誌ページは個々の指標を挙げていない）。論文の目次には、複数の指標を一つにまとめる「特許の質の複合指数」の節があるとされる（未検証）。

## 特許情報分析での使い道

この文献は、「特許の数を数える」から「特許の質を測る」へ進むときの標準的な参照先である。被引用数（forward-citations）、ファミリーサイズ（family-size）、請求項の数（claim-count）、一般性指数と独創性指数（generality-originality）、急進性指数（radicalness）の各項目は、この枠組みの部品として読める。

実務上の要点は、素の値ではなくコホートで比べることだ。たとえば 2005 年に出願した電池の特許の被引用数 10 件は、同じ年・同じ分野の特許の中での位置づけ（上位何パーセントか）で評価する。2020 年の特許と 2005 年の特許を素の被引用数で比べると、後者が有利になり、判断を誤る。この考え方は、件数は価値ではない（count-is-not-value）という落とし穴の対処法にもなる。

## 限界・その後

質は直接には観測できないため、指標は価値の代わりの目安にすぎない。引用の慣行や審査の方式は庁ごとに違い、EPO の特許で作った指標を米国や日本の特許にそのまま当てはめることはできない（未検証）。また、被引用数は時間がたたないと貯まらず、直近の出願には使いにくい。複数の指標を合成するときの重みづけにも、研究者の判断が入る。結果は、個別の特許の価値判断ではなく、集団の傾向を見るために使うのが安全である。
