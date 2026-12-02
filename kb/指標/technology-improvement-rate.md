---
id: technology-improvement-rate
title: 技術の性能の改善率（特許の引用の中心性による推定）
title_en: Technology Improvement Rate
type: 指標
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 政策]
level: 応用
tags: [引用, 研究開発, 経営判断, 統計, 米国]
origin: マサチューセッツ工科大学（MIT）の Magee らの研究グループ。Triulzi・Alstott・Magee（2020）が手法を検証し、Singh・Triulzi・Magee（2021）が全技術に広げた
related: [citation-analysis, main-path-analysis, hummon-doreian-1989, patentsview, technology-life-cycle, rd-theme-selection, technology-roadmap, country-filing-differences]
sources:
  - title: MIT Technology Rates, Overall Methodology
    url: https://technologyrates.mit.edu/overall-methodology/
    accessed: 2026-12-02
  - title: Singh, Triulzi, Magee, Technological improvement rate predictions for all technologies - Use of patent data and an extended domain description, Research Policy（2021）
    url: https://doi.org/10.1016/j.respol.2021.104294
    accessed: 2026-12-02
  - title: Triulzi, Alstott, Magee, Estimating technology performance improvement rates by mining patent data, Technological Forecasting and Social Change 158（2020）
    url: https://doi.org/10.1016/j.techfore.2020.120100
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations:
  requires: [citation-analysis, patentsview]
  complements: [main-path-analysis]
  limited_by: [country-filing-differences]
method:
  questions: [この技術の性能は 1 年にどれくらいの速さで良くなっていくか, 改善の速い技術と遅い技術はどれか]
  input:
    required: [技術領域ごとの特許の集合, 特許の引用ネットワーク全体（米国特許）]
    optional: [技術領域の性能の実測データ（学習と検証用）]
  output: [技術領域ごとの平均の中心性, 技術領域ごとの年あたりの性能の改善率の推定値]
  suitable_for: [研究開発の投資先の技術の伸びしろを比べる, 長期の技術の見通しで改善の速さの前提を置く]
  unsuitable_for: [1 社・1 製品の性能の予測, 短期の S 字の動きの判断, 改善率の確定値としての利用]
  quality_checks: [技術領域の特許の集合に別の技術が混ざっていないか抜き取りで確かめる, 出願の年と分野の違いを正規化した中心性を使っているか確かめる, 性能の実測データがある領域で推定値と突き合わせる]
  human_judgment: [技術領域の切り方, 性能の物差し（何を便益・何を費用とみるか）, 推定値を投資判断にどう使うか]
---
# 技術の性能の改善率（特許の引用の中心性による推定）

## 定義

技術の性能が 1 年あたり何 % 良くなるかを、その技術の特許が引用ネットワークの中でどれだけ中心にあるかから推定する指標である。ここでいう性能は、1 製品や 1 社ではなく技術領域全体の記録更新点の傾向で、「技術的な便益 ÷ 費用」の形（例: 重さあたりの出力、価格あたりの出力）で測る。長い目で見ると性能は指数関数的に伸びるとみなし、その伸びの速さを改善率とする [S1]。

中心性には、主経路分析と同じ Hummon と Doreian（1989）の探索経路の節点の対の数（SPNP: Search Path Node Pair）を使う。各特許の入次数・出次数、同じ分野への引用の割合、引用の年の差を保ったまま引用ネットワークを無作為に組み替え、その組み替えとの比で正規化する。これで出願の年や分野が違う特許どうしを比べられるようにしている [S1]。

## 何が分かるか

Triulzi らは、性能の実測データがある 30 の技術領域で調べ、領域の特許が米国特許の引用ネットワーク全体の中で中心にあるほど改善率が高いことを、交差検証で確かめた [S3]。MIT の説明では、領域の平均の中心性と改善率の対数の相関係数は 0.8 とされる [S1]。

Singh らはこれを広げ、米国特許の 97.2% を 1,757 の技術領域に割り当て、すべての領域の改善率を推定した。推定値は年 2% ほどから 216% ほどまで散らばり、8 割を超える技術は年 25% 未満だった。速い領域は少数の分野に集まり、集積回路やソフトウェアのアルゴリズムに基づく領域が上位に来た。要旨によれば、改善率は領域の特許件数とは強くは結びつかない [S2]。件数が多い技術が速く伸びているとは限らない、という読み方になる。

## 計算のしかた

1. 技術領域を、特許の集合として定める。MIT の研究では、分類の重なりを使う方法（COM: Classification Overlap Method）で領域に当たる特許を集め、それを自動化して広げた [S1]。
2. 米国特許の引用ネットワーク全体で、各特許の正規化した SPNP を計算する。対象は 1976〜2015 年の米国の実用特許 5,083,263 件 [S1]。
3. 領域ごとに中心性の平均を取り、性能の実測データで先に学習させた予測の式に入れて改善率を出す [S1]。式の具体的な係数は MIT のページには載っていない。

米国特許の引用データは、公的な一括データ（PatentsView など）から取れる。

## 具体例

Singh らの推定では、集積回路の領域の改善率がほかの多くの領域より高い [S2]。研究開発のテーマを比べるときに、たとえば「蓄電の領域 A は年 10%、照明の領域 B は年 30%」（架空の例）という推定値があれば、同じ投資で 10 年後に届く性能の差を見積もる前提になる。年 10% と 30% では、10 年で約 2.6 倍と約 13.8 倍の差になる（計算は複利）。

## 注意点

- 推定値は確率的な予測で、改善率そのものにもばらつきがある。改善率が一定という前提は良い近似にとどまる [S1]。
- 使うのは米国特許の引用だけである [S1]。米国の外で主に出願される技術や、国によって出願の性格が違う技術にそのまま当てはまるかは、これらの研究の範囲の外にある。
- 技術領域の切り方で結果が変わる。自分で領域を作るときは、混ざった技術を抜き取りで確かめる。
- 性能の物差しが複数ある技術では、物差しどうしで改善率が一致しないことがある [S1]。

## 関連

素材の引用関係は citation-analysis、同じ SPNP を使って発展の経路を描くのは main-path-analysis、SPNP の原典は hummon-doreian-1989。技術の成熟の段階を件数で見る technology-life-cycle と併せると、伸びしろの見立てを補える。使う場面は rd-theme-selection・technology-roadmap。
