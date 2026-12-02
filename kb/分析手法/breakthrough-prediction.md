---
id: breakthrough-prediction
title: 請求項の文章による影響の大きい特許の早期発見
title_en: Early Screening of Potential Breakthrough Patents from Claim Text
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 投資・提携]
level: 応用
tags: [機械学習, テキスト分析, 引用, 価値評価, 韓国]
origin: Choi・Yoon・Lee（2024 年プレプリント、2025 年論文、PatentHAN）
related: [forward-citations, claim-analysis, text-based-novelty, cd-index, patents-as-leading-indicator, count-is-not-value, patent-text-similarity, llm-patent-analysis]
sources:
  - title: "Early screening of potential breakthrough technologies with enhanced interpretability: A patent-specific hierarchical attention network model（Choi, Yoon, Lee, Computers & Industrial Engineering 203, 2025）"
    url: https://doi.org/10.1016/j.cie.2025.111034
    accessed: 2026-12-02
  - title: 同論文のプレプリント（arXiv 2407.16939）
    url: https://arxiv.org/abs/2407.16939
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [forward-citations]
  complements: [claim-analysis]
  alternative_to: [text-based-novelty]
  limited_by: [count-is-not-value]
method:
  questions: [出たばかりで引用がまだ付いていない特許のうち、将来よく引用されそうなものはどれか, その見込みを決めているのはどの請求項か]
  input:
    required: [請求項の文章（請求項ごとに分けたもの）, 学習用の過去の特許の被引用数]
    optional: [請求項の種類（独立・従属）, 分野を絞った母集団]
  output: [特許ごとの将来の被引用数の予測値, 予測の上位の特許の一覧, 請求項ごとの重み（どの請求項が予測に効いたか）]
  suitable_for: [新しい特許の中から先に読むものを選ぶ, 研究開発の監視で注目すべき特許の候補を出す]
  unsuitable_for: [予測値だけで特許の価値や技術の成否を決めること, 学習に使った分野と違う分野へのそのままの適用, 権利の強さの判断]
  quality_checks: [学習に将来の情報が混ざっていないか（予測の時点で手に入る情報だけか）, 予測の上位を専門家が読んで妥当か確かめる, 請求項ごとの重みが技術の中身と合っているか確かめる, 別の言語モデルや請求項の種類で結果が大きく変わらないか]
  human_judgment: [何をもって影響が大きいとみなすか（目的の変数の定義）, 対象の分野と期間, 上位の候補をどう扱うか]
---
# 請求項の文章による影響の大きい特許の早期発見

## 概要

特許の被引用数は影響の大きさの目安になるが、数が貯まるまで何年もかかる。この手法は、出願や公開の時点で手に入る請求項の文章から、将来の被引用数を機械学習で予測し、影響の大きくなりそうな特許を早めに選び出す。代表例の PatentHAN は、請求項を 1 項ずつ扱う階層型の注意（アテンション）の仕組みを持ち、どの請求項が予測に効いたかも示せる [S1][S2]。

## 使う場面

- 公開されたばかりの特許の中から、先に読むべきものを選びたいとき。
- 新しく公開された特許の定期監視（SDI: Selective Dissemination of Information）で、将来の主流になりうる技術の芽を拾いたいとき。
- 予測の根拠を、どの請求項に書かれた技術かで説明したいとき。PatentHAN は、根拠の見えない模型が実務で使われにくいことを動機に、解釈のしやすさを重視している [S2]。

## 進め方

1. 何を予測するかを決める。PatentHAN は、将来の被引用数を、影響の大きい技術の代わりの目安にした [S2]。
2. 学習用の母集団を作る。分野を絞った過去の特許について、請求項の文章と、一定の期間に付いた被引用数をそろえる。
3. 模型を組む。PatentHAN は次の 3 つでできている [S2]。
   - 特許向けに事前学習した言語モデル（請求項の専門用語の意味をとらえる）
   - 請求項ごとに分けて扱う階層の構造
   - 請求項どうしの関係に重みを付ける注意の仕組み
4. 学習させ、予測の時点より後の特許で当たり外れを確かめる。
5. 新しい特許に当てはめ、予測値の上位と、各特許で重みの大きい請求項を出す。

出力は、予測値の上位の一覧と、請求項ごとの重みである。

## 具体例

Choi らは医薬品の特許 35,376 件で事例研究を行い、早期発見に有効だったと報告している。請求項ごとの重みから、どの請求項が判定の要になったかを示し、別の言語モデルや請求項の種類でも結果を確かめた（要旨による）[S2]。比べた手法と精度の数値は要旨に無く、確かめていない（未検証）。

（架空の例）電池の正極材の特許を毎月 300 件ほど監視しているとき、予測値の上位 20 件だけを先に専門家が読み、重みの大きい請求項に書かれた材料の組成から注目の技術を拾う。

## 読み方と限界

- 予測しているのは被引用数であって、技術の価値や事業の成否ではない。被引用数は分野・年・特許庁の引用の付け方で変わるので、分野をまたいで予測値を比べない。
- 学習の母集団を作るときに、予測の時点では分からない情報（後から付いた引用や、後の版の文章）が入り込むと、精度を高く見積もる。時点をそろえて学習と評価を分ける。
- 医薬品の 1 分野での報告であり、ほかの分野でも同じ精度が出るかは分からない。
- 注意の重みは「模型がどこを見たか」であって、技術的な理由の説明そのものではない。重みの大きい請求項は、人が読んで確かめる。

## 関連

予測の目的の変数は forward-citations である。引用を待たずに文章から新しさを測る text-based-novelty は、同じ「早く見つけたい」という問いに別の角度から答える。cd-index は、引用が貯まった後に先行技術を置き換えたかを測る。請求項の中身を人が読み解く claim-analysis と組み合わせて、上位の候補を確かめる。被引用数の多さを価値と取り違えない注意は count-is-not-value を参照する。
