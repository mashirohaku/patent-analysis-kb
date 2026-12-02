---
id: patent-text-similarity
title: 特許向けの文書の埋め込みによる技術の距離の測定
title_en: Patent-to-Patent Technological Similarity with Patent Embeddings
type: 分析手法
stage: [分析]
purpose: [研究開発, 事業開発, 知財実務, 政策]
level: 応用
tags: [テキスト分析, 機械学習, 引用, 特許分類, 欧州]
origin: Hain・Jurowetzki・Buchmann・Wolf（2022、文章の埋め込みによる特許どうしの類似度）、Bekamiri・Hain・Jurowetzki（2021 年プレプリント、2024 年論文、PatentSBERTa）、Ghosh ほか（2024 年プレプリント、2026 年論文、PaECTER）
related: [embedding-clustering, semantic-search, citation-analysis, patenteb-2025, patent-ontology, technology-convergence, custom-classification, whitespace-analysis]
sources:
  - title: A text-embedding-based approach to measuring patent-to-patent technological similarity（Hain, Jurowetzki, Buchmann, Wolf, Technological Forecasting and Social Change 177, 2022）
    url: https://doi.org/10.1016/j.techfore.2022.121559
    accessed: 2026-12-02
  - title: "PatentSBERTa: A deep NLP based hybrid model for patent distance and classification using augmented SBERT（Bekamiri, Hain, Jurowetzki, Technological Forecasting and Social Change 206, 2024）"
    url: https://doi.org/10.1016/j.techfore.2024.123536
    accessed: 2026-12-02
  - title: PatentSBERTa のプレプリント（arXiv 2103.11933）
    url: https://arxiv.org/abs/2103.11933
    accessed: 2026-12-02
  - title: "PaECTER: Patent-level Representation Learning using Citation-informed Transformers（Ghosh, Rose, Erhardt, Buunk, Harhoff, PLOS ONE 21(10), 2026。arXiv 2402.19411）"
    url: https://doi.org/10.1371/journal.pone.0358188
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations:
  complements: [embedding-clustering, semantic-search, citation-analysis]
  validated_by: [patenteb-2025]
method:
  questions: [ある特許と技術的に近い特許はどれか, 2 つの特許群（企業・分野）は技術的にどれだけ離れているか, 分類コードが違っても中身の近い特許はどれか]
  input:
    required: [母集団の文章（請求項または要約）]
    optional: [分類コード（CPC など）, 審査官の引用（モデルの学習や結果の照合に使う）]
  output: [特許の組ごとの類似度, 近い順の特許の一覧, 類似度を辺とする特許のネットワーク, 近い特許の分類から推定した分類]
  suitable_for: [類似の特許の検索, 企業や分野どうしの技術の距離の比較, 近い特許の分類からの分類の推定, 技術の地図や知識の流れの土台]
  unsuitable_for: [類似度だけで新規性や侵害を判断すること, 文章に書かれていない技術の近さを言うこと, 学習データと大きく違う言語・分野へのそのままの適用]
  quality_checks: [近い順の上位を人が読んで技術的に近いか確かめる, 審査官の引用や分類との一致で類似度の妥当さを確かめる, 使ったモデル・入力の文章・設定を記録する, 別のモデルで結論が変わらないか確かめる]
  human_judgment: [入力の文章とモデルの選び方, 近いとみなす類似度の線引き, 距離を何の判断に使うか]
---
# 特許向けの文書の埋め込みによる技術の距離の測定

## 概要

特許の文章を、意味の近さが距離に反映される数値のベクトル（埋め込み）に変え、2 件の特許の技術がどれだけ近いかを数字で測る手法である。分類コードや引用は特許の一部にしか付かないか、付け方が粗いことがあるが、文章の埋め込みならすべての特許の組について近さを出せる。大量の特許の全部の組を扱えるように、埋め込みと近似の最近傍探索（近いものを高速に探す方法）を組み合わせた方法が提案されている [S1]。

## 使う場面

- ある特許や自社の技術と近い他社の特許を探すとき。
- 企業どうし、分野どうしの技術の距離を比べるとき。たとえば提携先の候補と自社の技術の重なりを測る。
- 近い特許に付いた分類から、対象の特許の分類を推定するとき [S3]。
- 特許を節点、類似度を辺とするネットワークにして、知識の流れや技術の変化を追うとき [S1]。

## 進め方

1. 入力の文章を決める。PatentSBERTa は請求項から埋め込みを作る [S3]。
2. 特許向けのモデルを選ぶ。
   - PatentSBERTa: 文の埋め込みモデル（Sentence-BERT）を特許向けに調整したもの [S2][S3]
   - PaECTER: 特許の文章で学習済みのモデル（BERT for Patents）を、審査官が付けた引用でつながる特許が近くなるように追加で学習させたもの。オープンソースとして公開されている [S4]
3. すべての特許をベクトルにし、組ごとに類似度（たとえばコサイン類似度）を出す。件数が多いときは近似の最近傍探索で近いものだけを取る [S1]。
4. 目的に合わせて使う。近い上位 K 件の分類から分類を推定する [S3]、類似度の高い組を辺にしてネットワークにする [S1]、などである。企業ごとにベクトルをまとめて距離を比べる使い方は、このデータベースでの整理である。
5. 上位の結果を人が読み、技術的に近いかを確かめる。

## 具体例

Hain らは、電気自動車の技術の特許に当てはめ、知識の流れを追う、技術の変化を地図にする、特許の質の指標を作る、という 3 つの使い方を示した。コードと指標は公開されている（要旨による）[S1]。

PatentSBERTa のプレプリントは、約 149 万件の特許で、近い上位 K 件の特許に付いた共通特許分類（CPC: Cooperative Patent Classification）から、サブクラス（663 区分）を推定した。正解率は 54%、F1 は 66% 超と報告している [S3]。

PaECTER は、引用の予測の課題で、特許向けの元のモデルや汎用の埋め込みモデル（E5・GTE・BGE）を上回った。本当に近い特許 1 件を無関係な特許 25 件に混ぜて並べさせると、近い特許の平均順位は 1.32 位だった（要旨による）[S4]。

## 読み方と限界

- 埋め込みは文章を数字にしたものなので、技術の近さと書き方の近さを分けられない。上位の結果を読み、技術の中身で近いかを確かめる。
- 引用で学習したモデルは、審査官の引用の付け方の癖も学ぶ。引用で妥当さを確かめるときは、学習と評価で同じ引用を使っていないかに気をつける。
- 類似度の数字の大きさはモデルごとに違う。モデルを替えたら線引きも決め直す。
- 近いことは、新規性が無いことや権利に触れることを意味しない。法的な判断は請求項を読んで行う。

## 関連

embedding-clustering は同じ埋め込みで母集団をグループに分ける手法で、この手法は組ごとの距離そのものを使う。semantic-search は距離を検索に使う。審査官の引用による近さは citation-analysis を参照する。特許向けの埋め込みモデルの比べ方は patenteb-2025 が評価の基準を示している。機能の三つ組で近さを測る patent-ontology とも組み合わせられる。
