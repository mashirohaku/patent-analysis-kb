---
id: automated-patent-landscaping
title: 種の特許から機械学習で母集団を広げる（半自動の母集団作り）
title_en: Automated Patent Landscaping
type: 検索技法
stage: [母集団作成]
purpose: [研究開発, 経営戦略, 政策, 事業開発]
level: 応用
tags: [母集団, 機械学習, 引用, 特許分類, 米国]
origin: Abood・Feltenberger（Google、2018、Artificial Intelligence and Law）。技術クラスタへの応用は Bergeaud・Verluise（2023、PLOS ONE）
related: [citation-search, classification-keyword-combination, noise-reduction, recall-precision, family-aggregation, search-strategy-documentation, semantic-search, population-determines-conclusion]
sources:
  - title: Automated patent landscaping（Abood, Feltenberger, Artificial Intelligence and Law, 2018）
    url: https://doi.org/10.1007/s10506-018-9222-4
    accessed: 2026-12-02
  - title: Automated Patent Landscaping の実装（google/patents-public-data の models/landscaping）
    url: https://github.com/google/patents-public-data/tree/master/models/landscaping
    accessed: 2026-12-02
  - title: Identifying technology clusters based on automated patent landscaping（Bergeaud, Verluise, PLOS ONE, 2023）
    url: https://doi.org/10.1371/journal.pone.0295587
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations:
  requires: [citation-search]
  alternative_to: [classification-keyword-combination]
  complements: [noise-reduction, recall-precision, family-aggregation]
method:
  questions: [検索式を組みにくい広いテーマで、関係する特許を漏れと混入を抑えて集めるにはどうするか, 同じ手順で複数の技術の母集団を同じ基準で作れるか]
  input:
    required: [人が選んだ種の特許（数百件）, 種と関係の薄い特許（反例）, 引用と分類コード, 要旨の文章]
    optional: [ファミリーの情報, 種を選ぶためのキーワードと分類の候補]
  output: [テーマに関係する特許（ファミリー）の集合, 特許ごとの関係の度合いの点数, 分類の模型の精度（F1 など）]
  suitable_for: [分類やキーワードで切りにくい新しい技術の母集団作り, 複数の技術を同じ手順で比べる研究・政策の分析, 手順を記録して作り直せる母集団作り]
  unsuitable_for: [1 件の漏れも許されない無効資料調査や侵害予防調査, 種を選ぶ人がいないテーマ, 要旨の無い特許が多い母集団]
  quality_checks: [種を一部入れ替えても広げた結果がほぼ同じか, 分類の模型の F1 を人の判定と比べる, 選別後の集合を抜き取りで読む, 主な出願人と発明者の顔ぶれが分野の常識と合うか]
  human_judgment: [種の特許の選び方, 関係の薄い例（反例）の選び方, テーマの境界, 最後に残す点数の線引き]
---
# 種の特許から機械学習で母集団を広げる（半自動の母集団作り）

## 概要

人が選んだ少数の「種」の特許から、引用と分類コードをたどって候補を広げ、広げすぎた分を機械学習の分類の模型で取り除いて、テーマの母集団を作る技法である。Google の Abood と Feltenberger が 2018 年に提案し、人の知見、書誌の決まりごと、機械学習を組み合わせた点が特徴である [S1]。実装は公開データの BigQuery を使う形で公開された（リポジトリは 2026 年 4 月に読み取り専用になった）[S2]。

## 使う場面

- 人工知能やゲノム編集のように、分類やキーワードの組み合わせでは境界を引きにくいテーマで母集団を作るとき。
- 複数の技術について、同じ手順・同じ基準で母集団を作り、比べたいとき。
- 検索式ではなく「種の一覧と手順」で母集団を記録し、作り直せるようにしたいとき。

## 進め方

1. **種を作る**: 人がテーマに合う特許を選ぶ。Bergeaud らは、共通特許分類（CPC: Cooperative Patent Classification）・キーワード・類似度の決まりで候補を出し、人が要旨を読んで判定して、技術ごとに 300 件以上の種を集めた [S3]。
2. **反例を作る**: テーマと関係の薄い特許（anti-seed）を用意する [S1]。人が「関係なし」と判定した候補を、見分けの難しい反例として学習に使うと強くなる [S3]。
3. **広げる**: 種に多い分類コードを持つ特許と、引用・被引用を 2 段たどった特許を候補に加える。数える単位はファミリーにそろえる [S3]。
4. **選別する**: 種と反例で学習させた分類の模型で、候補から関係の無いものを除く [S1]。Bergeaud らは要旨の文章を入力に、3 種類の模型を比べ、最も成績と安定性のよかった言語モデル（Transformer）を使った [S3]。
5. **確かめる**: 種を入れ替えても結果が変わらないか、精度の数字、主な出願人と発明者の顔ぶれを確かめる [S3]。

出力は、テーマの特許（ファミリー）の集合と、関係の度合いの点数である。

## 具体例

Bergeaud らは、Google Patents の約 1 億 2,000 万件の公報（約 7,000 万ファミリー）から、積層造形・ブロックチェーン・コンピュータビジョン・ゲノム編集・水素貯蔵・自動運転車の 6 技術の母集団を作った [S3]。分類の模型の F1（適合率と再現率の調和平均）の中央値は多くの技術で約 90%、自動運転車だけ 79% だった。種の一部を入れ替えても、広げた結果の重なりは平均で 89% を超えた [S3]。

比べると、決まりだけで選んだ候補の適合率は、分類で 0.01〜0.34、キーワードで 0.09〜0.89（平均 0.32）にとどまった [S3]。広げる段階では混入が多く、選別の模型が欠かせないことが分かる。

## 読み方と限界

- 母集団の質は種で決まる。種が一部の企業や下位の技術に偏ると、広げた結果も偏る。
- 自動運転車のように、人でも判定の割れるテーマでは精度が下がる。人工知能や「グリーン」のように概念の広いテーマには慎重に使う [S3]。
- 要旨で判定するため、要旨の無い特許は扱いにくい。英語の要旨を持つファミリーは公報全体の約 86% だった [S3]。
- 種を作る手作業は重い [S3]。網羅性を最優先する無効資料調査や侵害予防調査には、この技法だけでは足りない。

## 関連

検索式で母集団を作る classification-keyword-combination に対し、この技法は種と模型で母集団を定める。広げる段階は citation-search を、選別は noise-reduction を自動にしたものと見られる。結果の確かめには recall-precision、数える単位をそろえるには family-aggregation を使う。種の一覧と手順を残す点は search-strategy-documentation に通じる。
