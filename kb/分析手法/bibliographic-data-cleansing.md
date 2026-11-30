---
id: bibliographic-data-cleansing
title: 書誌データの整形：欠け・表記ゆれ・重複
title_en: Cleaning Patent Bibliographic Data
type: 分析手法
stage: [前処理]
purpose: [経営戦略, 研究開発, 知財実務, 事業開発]
level: 実務
tags: [データ整備, 品質管理, 統計]
origin: 特許データの分析で広く行う作業。WIPO のオープンソース特許分析の手引き（マニュアル第 2 版・ハンドブック）が手順を整理
related: [applicant-name-normalization, noise-reduction, family-aggregation, date-basis-selection, search-strategy-documentation, patstat, wipo-open-source-patent-analytics]
sources:
  - title: WIPO Manual on Open Source Patent Analytics (2nd edition), Chapter 10 Open Refine
    url: https://wipo-analytics.github.io/manual/open-refine.html
    accessed: 2026-11-30
  - title: WIPO Manual on Open Source Patent Analytics (2nd edition), Chapter 5 Datafields
    url: https://wipo-analytics.github.io/manual/datafields.html
    accessed: 2026-11-30
  - title: WIPO Patent Analytics Handbook, Chapter 4 Counting Patent Data
    url: https://wipo-analytics.github.io/handbook/patents.html
    accessed: 2026-11-30
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-30
relations:
  precedes: [applicant-name-normalization, family-aggregation, date-basis-selection]
  complements: [noise-reduction, search-strategy-documentation]
  validated_by: [wipo-open-source-patent-analytics]
method:
  questions: [取り出した書誌のどこが欠け、どこの形が揃っていないか, 1 つの欄に複数の値が入った件をどう数えるか, 同じ公報や事務的な再公開が二重に入っていないか]
  input:
    required: [公報番号, 種別コード, 日付の欄, 出願人・発明者・分類など複数の値が入る欄]
    optional: [取り出したデータベースの名前と取得日, 国ごとの種別コードの意味の資料]
  output: [整形後の表（元の列を残し、作った列を足したもの）, 複数の値を 1 行 1 値に分けた表, 欠けた件・直した件・除いた件の数と作業の記録]
  suitable_for: [件数・ランキング・推移の前の下ごしらえ, 複数のデータベースから取り出したデータの統合, 名寄せやファミリーへの集約の準備]
  unsuitable_for: [検索の当たり外れ（目的との関係）の判断, 文字列だけでの企業グループの判断]
  quality_checks: [形を揃える前後で件数（公報番号の数）が変わっていないか, 除いた件の数を理由ごとに記録したか, 欠けた件の割合を欄ごとに数えたか, 分けた表の行数を件数と取り違えていないか, 作業の記録と元のファイルを残したか]
  human_judgment: [欠けた件を除くか補うか, 除く種別コードの範囲, まとめる候補が本当に同じかの判断]
---
# 書誌データの整形：欠け・表記ゆれ・重複

## 概要

データベースから取り出した書誌は、そのままでは数えられないことが多い。空欄、日付や記号の書き方の違い、1 つの欄に複数の値が詰まった件、事務的な再公開による重複が混ざる。この手法は、集計の前にそれらを見つけて揃え、何をしたかを記録する前処理である。WIPO の手引きは、早い段階の雑音や不具合は後の工程で増幅すると注意している [S1]。

## 使う場面

- 件数・出願人ランキング・年次推移を出す前の下ごしらえ
- 複数のデータベースから取り出したデータを 1 つの表にまとめるとき
- 名寄せやファミリーへの集約の準備として

## 進め方

1. 元のファイルを残し、作業の記録（何をどう変えたか）を付け始める。作った列は名前で元の列と区別する [S1]。
2. 空欄を見つける。空欄に「NA」などの印を入れ、欄ごとに欠けた件の数を数える [S1]。国の情報は国内だけの出願で記録されないことがあるため、使う前に入っている件の割合を確かめる [S2]。
3. 形を揃える。公報番号の大文字・小文字、前後の空白、文字化け、日付の区切り記号を統一する。公報番号の先頭 2 文字から国の記号の列を作る、といった派生の列もここで足す [S1]。
4. 不正な値を拾う。日付が「0001-01-01」になっているなど、ありえない値は分布の端に現れる [S3]。
5. 複数の値の欄を分ける。出願人を区切り記号で分け、1 行 1 出願人の表を別に作る。行が増えるので、公報番号を行ごとに残す [S1]。
6. 重複と事務的な公報を除く。種別コードの意味は国と時期で違い、A が出願・B が登録というのは目安にすぎない。国際出願の調査報告書だけの再公開（A3）などは、通常は統計から外す [S2]。
7. 表記の揺れをまとめる候補を出し、人が確かめてからまとめる（詳しくは applicant-name-normalization）。

## 具体例

WIPO の手引きでは、約 1 万件の母集団の出願人の欄を区切り記号で分けると 15,884 行になった [S1]。この表の行数は特許の件数ではない。出願人の候補は 9,368 種あり、機械的なまとめ方を重ねると 7,875 種まで減ったが、ありふれた個人名や、法人格だけが違う別の会社を誤ってまとめる例も出た [S1]。

データの性質に由来する落とし穴もある。手引きは、国際出願には登録にあたる公報が無いのに種別コード B の国際出願が 2 件あった入力の誤りや、オーストラリアの 2000〜2003 年ごろの記録で国際出願の指定国が出願として数えられていた例を挙げている [S3]。米国は 2001 年より前は登録しか公開していないため、その時期の種別コードは調整が要る [S3]。

## 読み方と限界

- 形を揃える作業（手順 2〜5）は件数を変えない。その前後で公報番号の数が変わったら、どこかで行を失うか増やしている。手順 6 で除いた件は、理由ごとに数を別に記録する。
- 欠けた件を黙って除くと、国や時期によって欠け方が違う場合に偏りが入る。除いた数を報告に書く。
- 目的と関係のない文献の除去（noise-reduction）や、企業グループのまとめ方の判断は、この作業では決まらない。

## 関連

出願人の表記の揺れは applicant-name-normalization、同じ発明の公報の束ね方は family-aggregation、日付の選び方は date-basis-selection で扱う。作業の記録は、検索式の記録（search-strategy-documentation）と一緒に残すと再現しやすい。
