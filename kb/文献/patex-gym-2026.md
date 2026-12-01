---
id: patex-gym-2026
title: 'PatEx-Gym 2026 AI が自ら探す先行技術調査の評価基盤'
title_en: 'Novel or Not? PatEx-Gym: Agentic Prior-Art Search for Novelty Assessment in Patent Examination'
type: 文献
stage: [母集団作成, 解釈]
purpose: [知財実務, 研究開発]
level: 応用
tags: [生成AI, 機械学習, 審査, 母集団]
origin: 'Wang ほか（2026、arXiv 2610.33503）'
related: [prior-art-search, non-patent-literature-search, llm-patent-analysis, search-strategy-documentation]
sources:
  - title: 'Novel or Not? PatEx-Gym: Agentic Prior-Art Search for Novelty Assessment in Patent Examination（Wang ほか, arXiv 2610.33503, 2026）'
    url: https://arxiv.org/abs/2610.33503
    accessed: 2026-12-01
verification: 一部未検証
status: 現行
next_review: 2027-03-01
updated: 2026-12-01
relations: {}
---
# PatEx-Gym 2026 AI が自ら探す先行技術調査の評価基盤

## 書誌

Qiyao Wang ほか 8 名の論文で、2026 年 10 月 24 日に arXiv に投稿された（arXiv 2610.33503、19 ページ）[S1]。査読付きの掲載は本項の取得日の時点では確かめていない。

## 何を示したか

特許審査は、まばらにしか無い先行技術を見つけ、検索語を繰り返し直し、技術の証拠を読み、新規性の判断を拒絶理由通知（OA: Office Action）の形で書く、という一連の作業である。ところが既存の評価基準の多くは、あらかじめ限られた固定の候補の集合から選ぶ形で、探す→考える→判断する全体を測っていない、という問題意識から始まる [S1]。

PatEx-Gym は 3 つの部品からなる [S1]。

1. 評価課題（PatEx-Bench）: 実際の審査に近い約 1,000 の課題と、100 万件を超える特許・5 万 2,000 件の論文からなる 2 つの検索用の文献の集まり、そして AI が検索・文書の閲覧・推論・拒絶理由通知の作成を繰り返せる実行環境
2. 学習用の探索の記録の合成（PASS）: AI が「どの文書を開いたか」を関連の手がかりとして使い、人の注釈なしに探索の手順の記録を作る
3. 小さな基準の模型（PatEx-Agent）: 合成した記録で 40 億の規模の模型を追加で学習させたもの

実験からは 2 つの所見が出ている。最終の判断（新規性あり／なし）が当たったかだけでは審査の質を測りきれないこと、そして最先端の大きな模型でも先行技術を見つけること自体が難しいままであること [S1]。小さな PatEx-Agent は、はるかに大きな汎用の AI に近い成績を出したと報告している [S1]。

## 特許情報分析での使い道

- 生成 AI に先行技術調査（prior-art-search）を任せるとき、「結論が合っていたか」ではなく「どの文献を見つけ、どの証拠で判断したか」を記録させて確かめる、という評価の考え方の根拠になる。検索の手順の記録（search-strategy-documentation）と同じ発想で、AI の探索の跡を残す
- 特許だけでなく論文も検索の対象に入れている点は、非特許文献調査（non-patent-literature-search）を組み合わせる必要を裏付ける
- 候補の集合が与えられた評価（panorama-2025 など）での高い成績を、一から探す実務の精度と取り違えない

（架空の例）新しい樹脂組成物の新規性を下調べするとき、AI に検索語・開いた文献・判断の根拠段落を順に書き出させ、担当者がその記録を読んで、見落としがちな論文や別の分類の文献を追加で探す。

## 限界・その後

評価の課題と文献の集まりの国・言語の内訳は、要旨からは分からない（未検証）。審査官の判断を正解として扱うため、審査の見落としはそのまま正解の誤りになる。拒絶理由通知の作成まで含むが、侵害予防調査や無効資料調査のように目的が異なる調査にそのまま当てはまるとは限らない。
