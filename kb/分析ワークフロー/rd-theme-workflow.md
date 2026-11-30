---
id: rd-theme-workflow
title: 研究開発テーマを選ぶ流れ
title_en: R&D Theme Selection Workflow
type: 分析ワークフロー
stage: [目的設定, 母集団作成, 前処理, 分析, 解釈, 報告・活用]
purpose: [研究開発, 経営戦略, 事業開発]
level: 実務
tags: [研究開発, 新規事業, 出願動向, 経営判断, 権利情報]
origin: WIPO 特許ランドスケープ報告書作成のガイドライン（2015 年）の研究開発の意思決定・技術の監視・データ準備の記述をもとに、このデータベースの項目で組んだ整理
related: [rd-theme-selection, whitespace-analysis, fto-search, wipo-plr-guidelines, jpo-ipl-study-2020, confirmation-bias, keyword-bias, llm-hallucination, publication-lag, trade-secret-blindspot, count-is-not-value]
sources:
  - title: WIPO, Guidelines for Preparing Patent Landscape Reports（WIPO 刊行物 946、2015 年、PDF）
    url: https://www.wipo.int/edocs/pubdocs/en/wipo_pub_946.pdf
    accessed: 2026-11-30
  - title: 商事法務ポータル SH3626「経営戦略に資する知財情報分析・活用に関する調査研究」報告書を公表（2021 年 5 月）
    url: https://portal.shojihomu.jp/archives/33025
    accessed: 2026-11-30
  - title: EPO, Assessing the life cycle of technologies（Patent Knowledge News）
    url: https://www.epo.org/en/searching-for-patents/helpful-resources/patent-knowledge-news/assessing-life-cycle-technologies
    accessed: 2026-11-30
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-30
relations:
  complements: [whitespace-analysis]
  precedes: [fto-search]
  limited_by: [confirmation-bias, keyword-bias, llm-hallucination, publication-lag, trade-secret-blindspot, count-is-not-value]
  validated_by: [wipo-plr-guidelines, jpo-ipl-study-2020]
steps:
  - name: 判断の選択肢を確かめ、候補テーマと評価の軸、落とす条件を決める
    stage: 目的設定
    uses: [purpose-driven-analysis, hypothesis-driven-analysis]
    output: 候補テーマ 3〜10 件、評価の軸（勢い・混み具合・空白・権利の壁・自社の強み）、判断の選択肢（自社で開発・共同・技術の取得・見送り）、テーマを落とす条件の 1 枚
    gate: 評価の軸とテーマを落とす条件を分析の前に書き、依頼者と合意した。合意できなければ進まない
  - name: テーマごとに同じ基準で母集団をつくり、境界を記録する
    stage: 母集団作成
    uses: [classification-keyword-combination, keyword-design, recall-precision, search-strategy-documentation]
    output: テーマごとの検索式と母集団、テーマの境界（含めるもの・含めないもの）の記録
    gate: すべてのテーマで国・期間・数える単位をそろえ、既知の当たり文献が入ることを確かめた
  - name: ファミリーにまとめ、課題と解決手段の区分を付けて精度を確かめる
    stage: 前処理
    uses: [family-aggregation, applicant-name-normalization, custom-classification, classification-accuracy-check, llm-patent-analysis]
    output: 1 発明 1 行のデータ表と、課題・解決手段の区分の定義と付与結果
  - name: テーマごとの勢いと混み具合を測る
    stage: 分析
    uses: [filing-trend, technology-life-cycle, applicant-ranking, hhi]
    output: テーマ別の段階の判定、出願人数、上位への集中度の表
  - name: 課題×解決手段の空白と、自社と他社の厚みを探す
    stage: 分析
    uses: [problem-solution-matrix, whitespace-analysis, portfolio-analysis, technology-convergence]
    output: 空白の候補に印を付けた課題×解決手段の表、自社と他社の厚みの比較
  - name: 空白の理由と権利の壁を確かめ、テーマごとに評価する
    stage: 解釈
    uses: [combining-nonpatent-info, non-patent-literature-search, legal-status-search, claim-analysis, so-what-why-so]
    output: テーマ×評価軸の判定表（判定・根拠・根拠の強さ・残る懸念）
    gate: 空白の候補ごとに、理由（未開拓・技術的に成り立たない・別の言葉で出願・秘匿・未公開）を特許以外の情報か公報の精読で確かめた。確かめられない空白は仮説と書いた。軸の切り方を変えると空白が消えるなら工程 5 に戻る
  - name: 推奨の順位と次に要る調査を報告し、選んだテーマを監視する
    stage: 報告・活用
    uses: [sdi-monitoring, fto-search]
    output: 推奨の順位と理由、着手前に要る侵害予防調査の範囲、選んだテーマの監視の式
---
# 研究開発テーマを選ぶ流れ

## 概要

複数の候補テーマを、特許から見た勢い・混み具合・空白・権利の壁で同じ物差しにかけ、研究開発の着手の順位を決めるまでの流れである。世界知的所有権機関（WIPO）の特許ランドスケープ報告書のガイドラインは、研究開発の意思決定を報告書の主な目的の一つに挙げ、どの技術に特許があり、どの国で権利が生きているかを知る道具になるとする [S1]。特許庁の調査研究の解説でも、知財情報分析を使う場面として、経営・事業戦略の策定に次いで新たな研究開発テーマの検討が挙がっている [S2]。本項はこれらを、このデータベースの項目で 7 工程に組んだ整理である。

## 使う場面

- 研究所が、来期に資源を割り当てる候補テーマを 3〜10 件から絞るとき
- 事業部が、新しい分野に入るのに自社で作るか、外から技術を得るかを決めるとき
- 研究テーマの見直しで、続けるか止めるかの根拠がほしいとき

候補が 1 件だけで、その実施が他社の権利に当たるかを知りたいなら、この流れではなく侵害予防調査を使う。

## 工程

1 目的設定。選んだ後に何をするか（自社で開発・共同・技術の取得・見送り）を先に確かめる。ガイドラインは、新しい技術分野に入るときの報告書が、主要な担い手・発明者・技術の細分を示し、自社で開発するか外から得るかの判断を助けるとする [S1]。落とし穴は結論ありきの分析（confirmation-bias）で、本命のテーマを落とす条件も分析の前に書く。

2 母集団作成。テーマごとに母集団を作り、国・期間・数える単位をそろえる。そろっていないとテーマどうしを比べられない。落とし穴はキーワードの偏り（keyword-bias）で、本命のテーマだけ丁寧に式を作ると、そのテーマだけ大きく見える。

3 前処理。ファミリーにまとめ、課題と解決手段の区分を付ける。ガイドラインは、区分の枠はその分野に詳しい人の見方で作るのが望ましいとし、課題と解決手段の対応を整理して見せる方法も挙げる [S1]。生成 AI で区分を付けるなら、誤り（llm-hallucination）を抜き取りで確かめる。

4 分析（勢い）。出願の推移と成熟度でテーマの段階を見て、上位への集中度で後から入る余地を見る。欧州特許庁（EPO）は、初期の段階ほど大学の出願の割合が高くなりやすいことを補足している [S3]。落とし穴は出願から公開までの空白（publication-lag）で、直近の落ち込みを伸びの鈍化と読まない。

5 分析（空白）。課題×解決手段の表で件数の少ない升目を探し、自社と他社の厚みを重ねる。空白の候補は軸の粒度で変わるので、切り方を 2〜3 通り試す。

6 解釈。空白の理由を確かめ、権利の壁を見る。ガイドラインは、特許は他者を排除する権利なので研究を進められるかに影響し、研究のための例外の扱いは国で違うと述べる [S1]。空白に見えても、秘匿された技術（trade-secret-blindspot）や未公開の出願があるかもしれない。件数の多いテーマを有望と読む誤り（count-is-not-value）も避ける。EPO も、特許の図は製品・市場・代替技術の情報で補うよう勧める [S3]。空白が軸の切り方で消えるなら工程 5 に戻る。

7 報告・活用。推奨の順位と理由、残る懸念を表にし、選んだテーマで着手前に要る侵害予防調査の範囲を書く。選んだテーマの式は監視に登録する。

## 具体例

（架空の例）食品包装材のメーカーの研究所が、次の 3 年のテーマを 4 候補から選ぶ。工程 1 で、選んだテーマは自社で開発し、勢いが弱く空白も無いテーマは落とすと決める。工程 4 で、生分解性フィルムは出願人数とファミリー件数がそろって伸び、上位 3 社への集中も強いと分かる。工程 5 で、「酸素の遮断×紙の基材×塗工」の升目が空いて見えた。工程 6 で、周辺の公報と論文を読むと、空白の一部は「バリア層」という別の言葉で出願されていたため、件数を数え直す。残りの空白は、論文で関心が高まっている一方で特許はまだ少なく、仮説「未開拓」が残った。報告は「紙基材の塗工を第 1 候補とし、着手前に塗工液の組成に絞った侵害予防調査を行う」とまとめる。

## 読み方と限界

この流れで言えるのは、公開された出願から見たテーマの勢い・混み具合・空白の位置である。テーマが事業として成功するか、空白が本当に未開拓かは言えず、特許以外の情報と組み合わせて初めて判断に近づく。工程 2 で基準をそろえないとテーマの比較が崩れ、工程 6 を省くと「誰も要らないから空いている」升目を選んでしまう。工程の組み合わせはこのデータベースでの整理である。

## 関連

ユースケースは研究開発テーマの選定（rd-theme-selection）。空白の探し方はホワイトスペース分析（whitespace-analysis）、選んだ後の調査は侵害予防調査（fto-search）。手順の根拠は WIPO 特許ランドスケープ報告書作成のガイドライン（wipo-plr-guidelines）と特許庁の調査研究（jpo-ipl-study-2020）。落とし穴は本文の各工程に挙げたもの。
