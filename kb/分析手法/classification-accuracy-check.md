---
id: classification-accuracy-check
title: 分類付与の精度の確かめ方：抜き取りと一致率
title_en: Checking Classification Accuracy by Sampling and Agreement
type: 分析手法
stage: [前処理, 解釈]
purpose: [知財実務, 経営戦略, 研究開発, 事業開発]
level: 応用
tags: [品質管理, 統計, 特許分類, 機械学習, 生成AI]
origin: '一致の指標は Cohen のカッパ係数（1960 年）、適合率と再現率は情報検索の評価指標。特許ランドスケープでの精度の目安は WIPO のガイドライン（2015 年）'
related: [custom-classification, recall-precision, llm-patent-analysis, wipo-plr-guidelines, wipo-genai-landscape-2024]
sources:
  - title: 'WIPO Guidelines for Preparing Patent Landscape Reports（WIPO 刊行物 946 号、2015 年）8.3.3 節'
    url: https://www.wipo.int/edocs/pubdocs/en/wipo_pub_946.pdf
    accessed: 2026-11-30
  - title: 'McHugh ML. Interrater reliability: the kappa statistic. Biochemia Medica 22(3):276-282, 2012'
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3900052/
    accessed: 2026-11-30
  - title: 'NIST/SEMATECH e-Handbook of Statistical Methods 7.2.4.1 Confidence intervals（割合の信頼区間）'
    url: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm
    accessed: 2026-11-30
  - title: 'scikit-learn User Guide 3.4 Metrics and scoring（適合率・再現率・平均の取り方・Cohen のカッパ）'
    url: https://scikit-learn.org/stable/modules/model_evaluation.html
    accessed: 2026-11-30
  - title: 'WIPO Patent Landscape Report - Generative Artificial Intelligence (GenAI) 付録'
    url: https://www.wipo.int/web-publications/patent-landscape-report-generative-artificial-intelligence-genai/en/appendices.html
    accessed: 2026-11-30
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-30
relations:
  requires: [custom-classification]
  complements: [recall-precision, llm-patent-analysis]
  validated_by: [wipo-plr-guidelines]
  demonstrated_by: [wipo-genai-landscape-2024]
method:
  questions: [付けた分類はどれだけ正しいか, 区分の定義は人によって判断が割れないか, どの区分がどの区分と取り違えられているか, 何件抜き取れば精度を言えるか]
  input:
    required: [件ごとに付けた分類, 区分の定義書, 無作為に抜き取った件の題名・要約・請求項]
    optional: [2 人目の判定者, 付与に使った方法（人・検索式・機械学習・生成 AI）の記録]
  output: [抜き取り件数と精度の信頼区間, 人どうしの一致率とカッパ係数, 区分ごとの適合率・再現率と混同行列, マクロ平均とマイクロ平均]
  suitable_for: [独自分類を付けた母集団を集計に使ってよいかの判断, 機械学習や生成 AI による付与の精度の確認, 区分の定義の曖昧さの発見, 精度を報告書の方法の節に書くこと]
  unsuitable_for: [母集団の外にある漏れの発見, 件数の少ない区分の精度を少数の抜き取りで言い切ること, カッパ係数で分類器と正解を比べること]
  quality_checks: [抜き取りが無作為か確かめる, 正解を付ける人が付与の結果を見ずに判定したか確かめる, 精度に信頼区間と件数を添えたか確かめる, 定義を直すのに使った件とは別の件で測り直したか確かめる]
  human_judgment: [正解の判定, 合格とする精度の水準, 一致しない件の扱いと定義の直し方, 重視する区分（マクロ平均かマイクロ平均か）]
---
# 分類付与の精度の確かめ方：抜き取りと一致率

## 概要

独自分類を人・検索式・機械学習・生成 AI のどれで付けても、誤りは混じる。この手法は、無作為に抜き取った件に人が正解を付け、付与の結果と比べて精度を数字で示す。数字は 3 つ使う。抜き取りの精度の幅（信頼区間）、人どうしの一致の度合い（一致率とカッパ係数）、区分ごとの適合率と再現率である。母集団の検索の良し悪しを測る recall-precision とは対象が違い、こちらは「集めた件に付けた区分」の正しさを測る。

## 使う場面

- 独自分類を付けた母集団を、件数の集計やマトリクスに使う前
- 機械学習や生成 AI で分類を付け、全件を人が読めないとき
- 報告書の方法の節に、分類の精度を書くとき

## 進め方

1. 抜き取りの件数を決める。精度は割合なので、正規近似の信頼区間 p̂ ± 1.96√(p̂(1−p̂)/n) で幅を見積もれる [S3]。この式で計算すると、正しい割合が 90% のとき、50 件で約 ±8 ポイント、100 件で約 ±6 ポイント、200 件で約 ±4 ポイントになる。区分ごとの精度を言うには、区分ごとにこの件数が要る。件数が少ないときや割合が 0 や 1 に近いときは、正規近似より Wilson の区間が勧められている [S3]。世界知的所有権機関（WIPO）のガイドラインは、500 件未満の母集団なら全件を目で確かめるよう勧める [S1]。
2. 正解を作る。抜き取った件を、付与の結果を見ずに定義書に従って人が判定する。
3. 人どうしの一致を測る。2 人が同じ件を独立に判定し、一致率とカッパ係数 κ = (Pr(a) − Pr(e)) ÷ (1 − Pr(e)) を出す。Pr(a) は実際の一致の割合、Pr(e) は偶然に一致する割合である。値は −1〜1 で、0 は偶然と同じ程度を表す [S2]。McHugh は、一致率 80% 以上を求める教科書が多いことを紹介したうえで、κ は 0.60 未満では不十分とし、一致率と κ の両方を報告するよう勧める [S2]。比べる件は少なくとも 30 件とする [S2]。人どうしで割れる区分は、機械の精度を測る前に定義を直す。
4. 付与の結果を正解と比べる。区分ごとに、適合率（その区分と付けた件のうち正しかった割合）と再現率（正解がその区分である件のうち、その区分と付けられた割合）を出す [S4]。正解と付与の組み合わせを数えた表（混同行列）を作ると、誤りの行き先が分かる。
5. 全体をまとめる。マクロ平均は区分ごとの値の単純平均で、小さい区分の低い値を強く映す。マイクロ平均は件ごとに足し上げるので、大きい区分の値が効く [S4]。
6. 水準と比べて直す。WIPO のガイドラインは、正確な分析には再現率 90% 超と適合率 70% が要り、件数の少ない集合では 90% 近い適合率が要ることもあるとする [S1]。これは母集団についての目安だが、区分の精度を判断する参考になる。直したあとは、直すのに使った件とは別の件を抜き直して測る。
7. 抜き取り件数、信頼区間、κ、区分ごとの値、判定者、実行日を記録する。

## 具体例

WIPO の生成 AI の報告書（2024 年）は、言語モデル BERT（Bidirectional Encoder Representations from Transformers）で生成 AI の特許かどうかを判定する分類器を作り、抜き取りの試験で適合率 0.8、再現率 0.9、F1 値（適合率と再現率の調和平均）0.85 と報告した。ただし抜き取りの件数は付録に書かれていない [S5]。件数がないと、読み手は数字の幅を判断できない。

McHugh の論文の例では、222 件の比較で一致率 94%、κ 0.85、その 95% 信頼区間は 0.78〜0.92 だった。別の研究では一致率 94.2% でも κ は 0.555 にとどまった例が紹介されている [S2]。偶然に一致する割合が大きいほど κ は下がるためで、一致率だけでは判断を誤る [S2]。

（架空の例）電池特許 2,000 件に 5 区分を付け、無作為に 100 件を抜く。2 人の判定は 88 件で一致し、偶然の一致が 0.25 なら κ は (0.88 − 0.25) ÷ 0.75 = 0.84 になる。合意した正解と生成 AI の付与を比べると、「冷却構造」は付与 20 件のうち 18 件が正しく（適合率 0.90）、正解 24 件のうち 18 件を拾えた（再現率 0.75）。混同行列で、漏れた 6 件が「材料」に入っていたと分かり、定義書の境目を書き足す。

## 読み方と限界

- 抜き取りの精度は推定であり、幅がある。数字には件数と信頼区間を必ず添える。
- κ は、判定者が偶然に当てる前提に批判があり、1 つの区分に件が偏ると低く出やすい。一致率と並べて読む [S2]。
- κ は人どうしの判定を比べるための指標で、分類器と正解の比較には使わない。2 人を超える判定者や複数の区分を同時に付ける場合は、そのままでは扱えない [S4]。
- 正解も人の判断であり、人どうしの一致の度合いが、機械に期待できる精度のおおよその上限になる（未検証）。
- この確かめ方は、集めた件の中の区分の正しさしか測れない。母集団に入らなかった件の漏れは recall-precision で確かめる。

## 関連

区分の作り方は custom-classification、生成 AI で付ける手順は llm-patent-analysis。検索で集めた母集団の漏れと混入は recall-precision と noise-reduction で扱う。付けた区分の精度を確かめてから、problem-solution-matrix などの集計に進む。
