---
id: radicalness
title: 急進性指数
title_en: Radicalness Index
type: 指標
stage: [分析, 解釈]
purpose: [研究開発, 事業開発, 経営戦略]
level: 応用
tags: [引用, 価値評価, 特許分類, 新規事業]
origin: Shane（2001）が提案。OECD（2013）が重み付きの形で公開
related: [backward-citations, generality-originality, technology-convergence, patent-scope, whitespace-analysis, oecd-patent-quality-indicators]
sources:
  - title: OECD, Measuring Patent Quality - Indicators of Technological and Economic Value（Squicciarini ほか, 2013）
    url: https://www.oecd.org/en/publications/measuring-patent-quality_5k4522wkw1r8-en.html
    accessed: 2026-11-29
  - title: OECD, Measuring Patent Quality（同 PDF 全文。急進性は 53〜54 ページ）
    url: https://www.oecd.org/content/dam/oecd/en/publications/reports/2013/06/measuring-patent-quality_g17a22f5/5k4522wkw1r8-en.pdf
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  requires: [backward-citations]
  validated_by: [oecd-patent-quality-indicators]
method:
  questions: [別の分野の技術を持ち込んだ発明はどれか, 既存の延長でない発明の候補はどれか]
  input:
    required: [注目する特許の分類コード, 後方引用先の特許の分類コード]
  output: [急進性指数（0〜1。高いほど依拠する技術の幅が広い）, 値の高い特許の候補の一覧]
  suitable_for: [既存の延長でない発明の候補を絞る]
  unsuitable_for: [同時期・同分野の特許と比べた独自さの判断, 後の技術にもたらした変化の判断, 新しいことの証明]
  quality_checks: [分類の付与数が少ない特許で値が高く出ていないか見る, 分類改訂で付与数が変わっていないか確かめる, 独創性指数と併用するときは重複を意識する]
  human_judgment: [引用が発明者の発想の源かどうかの見極め, 候補を本当に新しい発明とみなすかの判断]
---
# 急進性指数

## 定義

ある特許が、自分とは違う技術分野の先行特許をどれだけ土台にしているかを表す指標である。Shane（2001）の考え方は、引用した先行特許の分類のうち、その特許自身には付いていない分類の数を数える、というものだ。自分の分野の外の知識に頼るほど、既存の枠組みと異なる発想の発明とみなす [S1]。

OECD の版では、数をそのまま使わず 0〜1 に規格化している。分子は、引用先の特許に付いている 4 桁の分類のうち注目する特許に付いていないものの数を、より細かい階層での出現回数で重み付けしたもの。分母は、引用先の分類の総数である。値が高いほど、依拠する技術の幅が広い [S1]。

## 何が分かるか

高い値は、別の分野の技術を持ち込んだ発明、つまり既存の延長でない発明を探す手がかりになる。ただし OECD 自身が述べるとおり、この指標は「先行技術との違い」を測る後ろ向きのものである。同時期の同分野の特許と比べて独自かどうか、後の技術にどんな変化をもたらしたかは分からない [S1]。引用の前後関係から急進性を 2 値で判定する別の研究（Dahlin と Behrens 2005）もあり、OECD は連続値の指標を開発中だと記している [S1]。

## 計算のしかた

必要なのは、注目する特許の分類コードと、後方引用先の特許の分類コードである。引用先の分類のうち、注目する特許に付いていないものの割合を求める。OECD の集計は、EPO の公報データと引用データベースを使い、PCT 出願の段階の引用も合わせている [S1]。公的な一括データでも、引用関係と分類コードがあれば同じ形で計算できる。

## 具体例

（架空の例）電池の特許 Y に付いている分類は H01M だけで、Y が引用した 10 件の先行特許の分類が H01M 6 件、C08L 3 件、G06N 1 件なら、自分に付いていない分類（C08L と G06N）の割合は 4/10 = 0.4 となる。引用先がすべて H01M なら 0 で、同じ分野の中で積み上げた発明と読める。

OECD の集計では、平均値は 1990 年の約 0.25 から 2009 年の約 0.35 に上がった。2009 年は微細・ナノ技術の特許が最も高く、IT による経営手法と制御技術が続いた [S1]。

## 注意点

- 付与されている分類が少ない特許は、引用先の分類が「自分にない分類」と数えられやすく、値が高く出る傾向があると考えられる（未検証）。分類の付与数に左右される。
- 分類改訂の影響を受ける。古い版の IPC を新版に置き換えると付与数が変わる [S1]。
- 独創性（引用先の分類の散らばり）との違い: 独創性は引用先がどれだけ散らばるかを見るが、急進性は自分の分野と違うかどうかを見る。両者は似た方向に動きやすいので、併用するときは重複を意識する。
- 引用は審査官が付ける場合が多く、発明者の発想の源ではない。急進性が高い特許は、新しいことの証明ではなく、候補を絞る手がかりにとどめる。

## 関連

素材になる backward-citations、散らばりを測る兄弟の指標 generality-originality、分類の掛け合わせで見る technology-convergence、空白を探す whitespace-analysis を参照。計算手順は oecd-patent-quality-indicators にまとまっている。
