---
id: ai-patent-definition-divergence
title: 'AI 特許は定義しだいで別の集合になる（Hötte ほか 2025）'
title_en: 'AI Patents Form Different Sets Depending on the Definition (Hötte et al. 2025)'
type: 事例
stage: [母集団作成, 解釈]
purpose: [政策, 経営戦略, 研究開発]
level: 実務
tags: [失敗事例, 母集団, 特許分類, キーワード, 政策, 統計]
origin: 'Hötte・Tarannum・Verendel・Bennett（2025 年、Industrial and Corporate Change）'
related: [keyword-bias, population-determines-conclusion, classification-keyword-combination, recall-precision, uspto-inventing-ai-2020, wipo-ai-trends-2019]
sources:
  - title: 'Hötte, Tarannum, Verendel, Bennett, Measuring artificial intelligence: a systematic assessment and implications for governance, Industrial and Corporate Change（2025 年 12 月 22 日オンライン公開、DOI 10.1093/icc/dtaf047）の掲載記録（Oxford University Research Archive）'
    url: https://ora.ox.ac.uk/objects/uuid:c7a02109-c13c-4a3b-b31f-7684dfb223c8
    accessed: 2026-12-06
  - title: '同論文の arXiv 版（arXiv:2204.10304、v3 2024-12-25）'
    url: https://arxiv.org/abs/2204.10304v3
    accessed: 2026-12-06
verification: 確認済み
status: 現行
next_review: 2027-12-06
updated: 2026-12-06
relations:
  limited_by: [keyword-bias]
---
# AI 特許は定義しだいで別の集合になる（Hötte ほか 2025）

## 概要

人工知能（AI）の特許を識別する 4 つの方法を同じ米国特許に当てはめると、拾われる特許の数も顔ぶれも大きく違い、4 つの方法すべてが AI とした特許は AI の特許全体の 1.4% にとどまった [S1]。どの発明が AI と数えられるかは定義で決まる、という結果である [S2]。

## 背景

AI の発明をどう扱うかは政策の大きな関心事で、その議論の土台には「AI の特許がどれだけ増えたか」「どの企業に集まっているか」という数字がある [S2]。ところが AI の特許の識別には、世界知的所有権機関（WIPO）や米国特許商標庁（USPTO）の方法のように、作り手ごとに異なる方法が使われてきた [S2]。

## 特許情報の使い方

Hötte らは 1990〜2019 年の米国特許に、キーワードによる方法、AI 分野の論文を引用しているかによる方法、WIPO の方法、USPTO の方法の 4 つを当てはめて比べた [S2]。誤りが起きる工程は母集団作成である。1 つの定義だけで母集団を作ると、別の定義では件数も重なりも違うことが見えないまま、「AI の特許の伸び」や「主要企業」を結論にしてしまう。

防ぎ方として次が考えられる（この論文の結果からの応用で、著者が示した手順ではない。推測）。定義を 2 つ以上並べて件数・重なり・上位出願人を比べる。結論が定義を変えても残るかを確かめる。使った定義と検索式を報告に書く。

## 結果

各方法が AI とした特許の割合は、2019 年の米国特許全体の 3〜17% と大きく開いた [S2]。4 つの方法の重なりは小さく、すべてが AI とした特許は 1.4%（arXiv 版では 1.37%）だった [S1][S2]。最近の AI のキーワードで拾った最も小さい集合が、汎用技術（多くの分野に広がる技術）としての性格を最も強く示した [S2]。一方、どの方法でも AI の発明は少数の企業に集まっていた [S2]。著者らは、政策は複数の分類方法を考えるべきだとした [S2]。

## 学び

- 新しい技術の母集団は、定義を変えると件数が数倍動き、中身もほとんど重ならないことがある（population-determines-conclusion）。
- キーワードだけ、分類だけの定義は、それぞれ違う偏りを持つ。掛け合わせ方と再現率・適合率を記録する（classification-keyword-combination、recall-precision）。
- 公的機関の AI 特許の報告書（uspto-inventing-ai-2020、wipo-ai-trends-2019）を引くときは、どの定義の数字かを添える。
- 定義を変えても変わらない結論（この例では企業への集中）は、強く言える。

## 注意

本項は論文の要旨と掲載記録にもとづく。本文の表（方法ごとの件数・出願人の順位）は確かめていない。4 つの方法のどれかが正しいという結論の論文ではなく、どれを使うかで見える姿が変わることを示したものである。
