---
id: custom-classification
title: 独自分類の設計と付与
title_en: Custom Technology Categorization
type: 分析手法
stage: [前処理, 分析]
purpose: [経営戦略, 研究開発, 事業開発, 知財実務]
level: 実務
tags: [特許分類, データ整備, 品質管理, テキスト分析]
origin: 'WIPO 特許ランドスケープ報告書作成のガイドライン（Trippe、2015 年）の「技術の区分の作成」で手順が整理されている'
related: [family-aggregation, classification-accuracy-check, problem-solution-matrix, llm-patent-analysis, wipo-plr-guidelines, keyword-bias, jpo-tech-trend-surveys, wipo-ai-trends-2019]
sources:
  - title: 'WIPO Guidelines for Preparing Patent Landscape Reports（WIPO 刊行物 946 号、2015 年）8.3.3〜8.3.5 節'
    url: https://www.wipo.int/edocs/pubdocs/en/wipo_pub_946.pdf
    accessed: 2026-11-30
  - title: 'WIPO Patent Landscape Report - Generative Artificial Intelligence (GenAI) 付録'
    url: https://www.wipo.int/web-publications/patent-landscape-report-generative-artificial-intelligence-genai/en/appendices.html
    accessed: 2026-11-30
  - title: 'WIPO Patent Landscape Report - Generative Artificial Intelligence (GenAI) 目次と各章の要旨'
    url: https://www.wipo.int/web-publications/patent-landscape-report-generative-artificial-intelligence-genai/en/index.html
    accessed: 2026-11-30
  - title: 'Rezazadegan and Moein Farsani, Unsupervised Interpretable Similarity (UIS): A zero-shot framework and benchmark for patent landscaping and technology mapping, World Patent Information 87, 102514, 2026（書誌）'
    url: https://doi.org/10.1016/j.wpi.2026.102514
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-12-02
relations:
  requires: [family-aggregation]
  precedes: [classification-accuracy-check, problem-solution-matrix]
  complements: [llm-patent-analysis]
  validated_by: [wipo-plr-guidelines]
  limited_by: [keyword-bias]
  demonstrated_by: [jpo-tech-trend-surveys, wipo-ai-trends-2019]
method:
  questions: [母集団を事業や研究の見方に合う技術の区分にどう分けるか, 各件はどの区分に入るか, 区分ごとの件数・出願人・時期はどうなっているか]
  input:
    required: [ファミリー単位に集約した母集団の題名・要約・独立請求項]
    optional: [公的分類（IPC・CPC・FI）, 分野の専門家の意見, 業界で通用している技術の区分け, 区分ごとの説明文（教師データ無しで類似度により付けるとき）]
  output: [件ごとの独自分類の列, 区分の定義書, 区分ごとの件数・出願人の表]
  suitable_for: [公的分類が事業の見方と合わない分野の整理, 課題×解決手段マトリクスなど区分を軸にした表の下ごしらえ, 公的分類が追いついていない新しい技術の区分]
  unsuitable_for: [別の報告書の区分との数字の直接比較, 区分の切り方に左右されない結論を出すこと]
  quality_checks: [付与の結果を抜き取りで確かめる, 1 区分か複数区分かの扱いと付与の方法を記録したか確かめる, 人手で付けたとき前半と後半で判断がぶれていないか 2 周目で見直す, ファミリーの代表の選び方で区分が変わらないか確かめる, 類似度で付けたとき区分の説明文の書き方を変えても結果が保たれるか確かめる]
  human_judgment: [区分の切り方と粒度, 区分の合意, 1 件を複数区分に入れるかどうか, 迷った件の判定, 類似度で付けるときの区分の説明文と振り分けの閾値]
---
# 独自分類の設計と付与

## 概要

特許庁が付ける分類（国際特許分類（IPC）・協働特許分類（CPC）・FI（File Index））とは別に、分析の目的に合わせて技術の区分（独自分類）を作り、母集団の各件に付ける前処理である。区分ごとの件数・出願人・推移を数える土台になるため、区分の切り方と付け方の一貫性が、そのまま結論の信頼性を決める。世界知的所有権機関（WIPO）のガイドラインは、特許ランドスケープ報告書（PLR: Patent Landscape Report）の多くが分野の中の下位の区分ごとの関心の大きさと時期を示すことを狙うとし、分析の前に区分を決めて文献を振り分けるよう求めている [S1]。

## 使う場面

- 公的分類の区分が、事業や研究の見方と合わないとき。ガイドラインは、公的分類は審査の仕事を分けるために作られており、利用者の事業の必要と一致するのはまれだと指摘する [S1]
- 課題×解決手段マトリクスや、出願人×区分の表を作る前
- 新しい技術で、公的分類の区分がまだ追いついていないとき

## 進め方

1. 母集団を整える。名寄せとファミリー単位への集約を先に済ませる。ファミリーのどの文書を代表にするかで、区分の根拠になる文章が変わるためである [S1]。
2. 区分の案を作る。分類記号から作ることもあるが、ガイドラインは、分野の専門家の意見をもとに、業界で通用している見方で区分を作るのが望ましいとする。利用者が慣れた枠組みで結果を読めるからである [S1]。
3. 区分について関係者の合意をとり、そのあとで付与の方法を選ぶ [S1]。
4. 1 件を 1 区分だけに入れるか、複数の区分を許すかを決める。1 区分に限るなら、独立請求項を読んで主な焦点を判断する [S1]。
5. 付与の方法を選ぶ。ガイドラインが挙げるのは、公的分類の記号を区分に対応づける、区分ごとに検索式を作る、題名・要約・独立請求項を並べた表を読みながら人が付ける、機械学習や意味解析で半自動・自動に付ける、などである [S1]。区分ごとの検索式は、区分の境がはっきりしていて複数区分にまたがる文献が少ないときに効く。人が読んで付ける方法は正確だが時間がかかり、読み進めるうちに判断がぶれるため、一巡したあと 2 周目で付け直すことがある [S1]。
6. 定義書を作る。区分ごとに定義文、含める例・含めない例、迷った件の扱いを書き、付ける人が替わっても同じ判断になるようにする（実務上の工夫で、出典では確かめていない）（未検証）。
7. 精度を確かめ、方法を記録する。区分の作り方、付与の方法、複数区分の扱いは、報告書の方法の節に明記する [S1]。

出力は、件ごとの区分の列（元のデータの列は残して足す）、区分の定義書、区分ごとの件数・出願人の表である。

付与の方法には、正解を付けた教師データを用意せずに（ゼロショットで）、区分の説明文と特許の文章の似かよりで振り分けるやり方もある。Rezazadegan と Moein Farsani は、解釈できる教師なしの類似度（UIS: Unsupervised Interpretable Similarity）と名付けた枠組みと、特許ランドスケープと技術の地図づくりのための評価用データ（ベンチマーク）を発表した [S4]（題名と書誌の範囲。類似度の計算のしかた、どの単位で解釈できるのか、精度は未検証）。教師データを作る手間が要らないので、区分を何度か作り直す初期の段階に向く（未検証）。一方で、説明文の書き方が付与の結果を左右するので、定義書の定義文をそのまま説明文に使い、抜き取りで確かめる手順は人が付けるときと変わらない（このデータベースでの整理）。

## 具体例

WIPO の太陽熱調理器の報告書は、ファミリーを「調理システム全体」と「部品（調理器にも使える部品を含む）」の 2 つに大きく分けた。前者は加熱の方式で分け、さらに集光器・追尾装置・蓄熱などの部品で下位に分けている [S1]。事業の見方（完成品を売るのか、部品を売るのか）がそのまま第 1 層になっている点が、公的分類との違いである。

WIPO の生成 AI（GenAI: Generative AI）の報告書（2024 年）は、モデルの種類、出力の形（画像・動画、文章、音声、コード、3 次元、分子など）、応用分野の 3 つの見方で区分を作った [S2]。応用分野は 21 に分けている [S3]。各区分は題名・要約・請求項への検索語と分類記号の組み合わせで付け、応用分野が読み取れない件は「ソフトウェア・その他」に入れた [S2]。受け皿の区分を最初から用意しておくと、どこにも入らない件を無理に押し込まずに済む。

## 読み方と限界

- 区分の切り方で結論が変わる。区分は分析の問いに合わせて作るものなので、別の報告書の区分の数字とは直接比べられない。
- 公的分類から作る区分は再現しやすいが、特許庁によって分類の体系や付け方の細かさが違う [S1]。分類の改訂で記号が変わることにも注意する。
- 区分ごとの検索式で付けると、検索語の偏りがそのまま区分の偏りになる（keyword-bias）。
- ファミリーの代表 1 件だけを読んで付けると、別の出願にしか書かれていない側面が落ちる [S1]。
- 人が付けても機械が付けても誤りは混じる。付けたあとに抜き取りで確かめるまでが、この手法の一部である。

## 関連

公的分類そのものは ipc・cpc・fi-fterm、改訂の影響は classification-revision。付けた区分の精度の確かめ方は classification-accuracy-check、生成 AI で付ける手順は llm-patent-analysis、付けた区分を軸に表にするのは problem-solution-matrix。前の工程のファミリー単位への集約は family-aggregation。出願人の名寄せ（applicant-name-normalization）が出願人の表記をまとめるのに対し、本項は技術の側をまとめる前処理である。
