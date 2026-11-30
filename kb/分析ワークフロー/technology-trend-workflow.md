---
id: technology-trend-workflow
title: 技術の動向をつかむ流れ
title_en: Technology Trend Analysis Workflow
type: 分析ワークフロー
stage: [目的設定, 母集団作成, 前処理, 分析, 解釈, 報告・活用]
purpose: [研究開発, 経営戦略, 政策]
level: 実務
tags: [出願動向, 母集団, 統計, 可視化, 研究開発, 品質管理]
origin: WIPO 特許ランドスケープ報告書作成のガイドライン（2015 年）の計画・データ準備・報告の工程を、このデータベースの項目で組み直した整理
related: [technology-trend-survey, technology-roadmap, wipo-plr-guidelines, jpo-tech-trend-surveys, confirmation-bias, keyword-bias, family-double-counting, llm-hallucination, publication-lag, count-is-not-value]
sources:
  - title: WIPO, Guidelines for Preparing Patent Landscape Reports（WIPO 刊行物 946、2015 年、PDF）
    url: https://www.wipo.int/edocs/pubdocs/en/wipo_pub_946.pdf
    accessed: 2026-11-30
  - title: EPO, Assessing the life cycle of technologies（Patent Knowledge News）
    url: https://www.epo.org/en/searching-for-patents/helpful-resources/patent-knowledge-news/assessing-life-cycle-technologies
    accessed: 2026-11-30
  - title: WIPO Manual on Open Source Patent Analytics, Introduction（オンライン版）
    url: https://wipo-analytics.github.io/manual/introduction.html
    accessed: 2026-11-30
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-30
relations:
  limited_by: [confirmation-bias, keyword-bias, family-double-counting, llm-hallucination, publication-lag, count-is-not-value]
  validated_by: [wipo-plr-guidelines]
  demonstrated_by: [jpo-tech-trend-surveys]
steps:
  - name: 誰が何を決めるために動向を知りたいかを決め、問い・範囲・対象外を書く
    stage: 目的設定
    uses: [purpose-driven-analysis, technology-trend-survey, hypothesis-driven-analysis]
    output: 依頼の 1 枚（決める人、問い、技術の範囲と対象外、対象国、期間、数える単位、併せて見る特許以外の情報）
    gate: 依頼者と問い・範囲・対象外・数える単位を文書で合意できた。合意できなければ母集団づくりに進まない
  - name: 分類とキーワードで母集団をつくり、漏れとノイズを抜き取りで測る
    stage: 母集団作成
    uses: [classification-keyword-combination, keyword-design, recall-precision, noise-reduction, search-strategy-documentation]
    output: 検索式の記録と、精査した母集団
    gate: 既知の当たり文献が入っており、抜き取りで測った漏れとノイズが目的に照らして許せる水準にある。足りなければ式を直す
  - name: ファミリーにまとめ、出願人をそろえ、集計に使う年を決める
    stage: 前処理
    uses: [family-aggregation, applicant-name-normalization, date-basis-selection, bibliographic-data-cleansing]
    output: 1 発明 1 行にまとめ、出願人の名寄せと年の基準を決めたデータ表
  - name: 技術区分の枠を決めて各文献に付け、付け方の精度を確かめる
    stage: 前処理
    uses: [custom-classification, classification-accuracy-check, llm-patent-analysis]
    output: 技術区分の定義表と、区分を付けたデータ表
  - name: 年次推移・成熟度・国・出願人・区分を集計して動きを描く
    stage: 分析
    uses: [filing-trend, growth-rate, technology-life-cycle, applicant-ranking, family-analysis, technology-convergence]
    output: 年次推移、成熟度マップ、国別・出願人別・区分別の表と図
  - name: 論文・市場・企業発表と並べ、事実から示唆へ持ち上げる
    stage: 解釈
    uses: [combining-nonpatent-info, patents-as-leading-indicator, so-what-why-so, macro-semi-micro]
    output: 示唆ごとに、特許の根拠・特許以外の裏付け・仮説のままの部分を分けた表
    gate: どの示唆にも根拠の図表があり、特許以外の裏付けが無いものは仮説と明記した。母集団を少し広げても結論が保たれる。保たれなければ母集団づくりに戻る
  - name: 結論・方法・限界を報告し、同じ式で定点観測に引き継ぐ
    stage: 報告・活用
    uses: [patent-map, search-strategy-documentation, sdi-monitoring]
    output: 要約、方法と限界の節、付録の検索式、定期監視に登録する式
---
# 技術の動向をつかむ流れ

## 概要

ある技術分野で、いつ・どこで・誰が・どの技術要素に力を入れてきたかを特許から描き、研究開発や事業、政策の判断に渡すまでの流れである。世界知的所有権機関（WIPO）の特許ランドスケープ報告書（PLR: Patent Landscape Report）作成のガイドラインは、報告書を、ある分野の出願の活動と傾向を見渡して具体的な問いに答えるものと位置づけ、作り方の章を計画→検索→データの準備→統計分析→報告→評価の順の節で組んでいる [S1]。本項はその順を、このデータベースの項目に当てはめて 7 工程に組み直した整理である。

## 使う場面

- 研究開発部門が、新しい分野に入る前に担い手と勢いを知りたいとき
- 経営層が、主力技術が成熟しつつあるかを確かめたいとき
- 行政が、支援する技術分野の事実の土台を作りたいとき

特定の製品が他社の権利に当たるかを知りたいときは、この流れではなく侵害予防調査を使う。動向の集計からは個々の権利の有無は言えない。

## 工程

1 目的設定。決める人と問いを先に書く。ガイドラインは、対象国・期間・ファミリーのまとめ方・非特許文献を含めるかを作業前に合意し、対象外も明記するよう求めている [S1]。落とし穴は結論ありきの分析（confirmation-bias）で、「伸びているはず」という前提を問いに混ぜない。合意ができるまで次へ進まない。

2 母集団作成。分類とキーワードを掛け合わせ、ノイズを読んで除き、式を記録する。ガイドラインは、正確な分析の前提として再現率 90% 超・適合率 70% 程度を目安に挙げ、届かなければ人手で読むことを勧める [S1]。落とし穴はキーワードの偏り（keyword-bias）で、別の言葉で書く出願人が丸ごと抜ける。

3 前処理（整える）。ガイドラインはデータ準備の中で、表記のゆれの整理とグループ化、ファミリーへのまとめ、使う年の選択を順に扱い、選んだ方法は報告の方法の節に書いて全体で統一するよう述べる [S1]。落とし穴はファミリーの二重計上（family-double-counting）で、多くの国に出す企業ほど大きく見える。

4 前処理（区分を付ける）。技術区分は特許分類だけで決めず、その分野に詳しい人の見方で枠を作るのが望ましく、1 件を複数の区分に入れるかも先に決める、とガイドラインは述べる [S1]。生成 AI で付けるなら、番号や出願人の取り違え（llm-hallucination）を抜き取りで確かめる。

5 分析。年次推移から入り、成熟度を見る。欧州特許庁（EPO）は、国際的なファミリー件数と出願人数を 2 軸に取り、年をたどって段階を読む図を示している。数えるのはファミリー単位で、出願人名はそろえてから数える [S2]。落とし穴は出願から公開までの空白（publication-lag）で、出願年で数えると直近 2 年ほどが落ち込む。ガイドラインも、直近を外すか線を引いて注記する方法を挙げている [S1]。

6 解釈。EPO は、成熟度の図を製品・市場・代替技術・商標などの情報で補うよう勧めている [S2]。図ごとに「だから何か」を 1 文書き、裏付けの無いものは仮説と書く。落とし穴は件数は価値ではない（count-is-not-value）。母集団を少し変えて結論が崩れるなら、工程 2 に戻る。

7 報告・活用。ガイドラインは、要約、技術の背景、方法（検索・前処理・分析手法・限界）、分析の節を報告に入れるよう示す [S1]。報告で終えず、同じ式を定期監視に登録すると、次の年は差分だけ読めばよい。ガイドラインも、一度作った報告書を土台に継続して監視できると述べる [S1]。

## 具体例

（架空の例）部材メーカーの研究所長が「固体電解質の分野に来期から人を付けるか」を決めたい。工程 1 で、範囲を固体電解質の材料と製法、対象外を電池の構造とし、日米欧中韓・過去 20 年・ファミリー単位と合意する。工程 2〜4 で約 3,000 ファミリーに絞り、材料系統 5 区分を付ける。工程 5 で、硫化物系はファミリー件数と出願人数がそろって伸びる成長の形、酸化物系は出願人が減って件数を保つ形と分かる。工程 6 で学会発表と量産計画の発表を並べ、硫化物系は「大手が量産に向けて集まっている」、酸化物系は「担い手が絞られた」と読む。報告は「人を付けるなら、混み合う硫化物系より、出願人が絞られた酸化物系の製法で差を付ける余地を先に調べる」とまとめ、両系統の式を半年ごとの監視に登録する。

## 読み方と限界

この流れで言えるのは、公開された出願から見た技術の活動量とその移り変わりである。市場での普及の段階や、各社の技術の優劣は言えない。工程 3 を省くと件数の比較が出願先の国の数でゆがみ、工程 6 を省くと活動量をそのまま有望さと読み違える。工程の順は WIPO の手引き [S1] とオープンソースの分析マニュアルが示す流れ（予備検索→本検索→中核データ→整理→可視化と報告）[S3] に沿うが、各工程に当てた項目の組み合わせはこのデータベースでの整理である。

## 関連

ユースケースは技術動向調査（technology-trend-survey）と技術ロードマップの作成（technology-roadmap）。公開の実例は特許庁 特許出願技術動向調査（jpo-tech-trend-surveys）、手順の根拠は WIPO 特許ランドスケープ報告書作成のガイドライン（wipo-plr-guidelines）。落とし穴は本文の各工程に挙げたもの。
