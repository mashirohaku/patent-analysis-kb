---
id: use-discovery-workflow
title: 技術シーズの用途を探す流れ
title_en: Workflow for Discovering Applications of Technology Seeds
type: 分析ワークフロー
stage: [目的設定, 母集団作成, 前処理, 分析, 解釈, 報告・活用]
purpose: [事業開発, 研究開発, 経営戦略]
level: 実務
tags: [新規事業, 研究開発, キーワード, 特許分類, テキスト分析]
origin: WIPO 特許ランドスケープ報告書作成のガイドライン（2015 年）の作成手順を、用途探索に合わせてこのデータベースで組み直したもの
related: [use-discovery, keyword-bias, trade-secret-blindspot, count-is-not-value, wipo-plr-guidelines, fujifilm-tech-diversification]
sources:
  - title: WIPO Guidelines for Preparing Patent Landscape Reports（WIPO Publication 946、2015 年、PDF）
    url: https://www.wipo.int/edocs/pubdocs/en/wipo_pub_946.pdf
    accessed: 2026-11-30
  - title: 商事法務ポータル SH3626「経営戦略に資する知財情報分析・活用に関する調査研究」報告書を公表（山内真之、2021 年 5 月）
    url: https://portal.shojihomu.jp/archives/33025
    accessed: 2026-11-30
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-30
relations:
  limited_by: [keyword-bias, trade-secret-blindspot, count-is-not-value]
  validated_by: [wipo-plr-guidelines]
  demonstrated_by: [fujifilm-tech-diversification]
steps:
  - name: 決める内容を合意し、技術を機能と効果の言葉で棚卸しする
    stage: 目的設定
    uses: [purpose-driven-analysis, hypothesis-driven-analysis]
    output: 決める人・決める内容・期限の 1 枚と、技術要素を機能と効果の言葉で書いた一覧
    gate: 何を決めるために用途を探すか（試作する用途を選ぶ、共同研究先に打診する など）が依頼者と合意でき、技術要素が製品名でなく機能と効果の言葉で書けている
  - name: 機能の言葉で、分野を限らずに母集団を作る
    stage: 母集団作成
    uses: [keyword-design, semantic-search, classification-keyword-combination]
    output: 技術要素ごとの検索式と母集団、検索の記録
  - name: 母集団の混入を除き、出願人をそろえる
    stage: 前処理
    uses: [noise-reduction, recall-precision, applicant-name-normalization]
    output: 精査済みの母集団と、除いた条件・前後の件数の記録
  - name: 用途の候補に分ける
    stage: 分析
    uses: [problem-solution-matrix, technology-convergence, embedding-clustering]
    output: 用途（使われる製品・分野）×課題の表と、分類の共起から見た隣接分野の一覧
  - name: 候補ごとの混み具合と空きを並べる
    stage: 分析
    uses: [applicant-ranking, growth-rate, whitespace-analysis]
    output: 候補ごとの件数・伸び・主な出願人・空白の一覧
  - name: 特許以外の情報で需要と参入の余地を確かめる
    stage: 解釈
    uses: [combining-nonpatent-info, so-what-why-so, fto-search]
    output: 候補 3〜5 件の評価表（解決する課題、既存の方式、需要の根拠、参入の余地、他社の権利）
    gate: 残した候補それぞれに、特許以外の需要の根拠が 1 つ以上あり、件数が少ない理由（未開拓か、需要が無いか）を説明できる。できなければ用途の分け方の工程か母集団作成に戻る
  - name: 候補を絞って報告し、次の一手を決める
    stage: 報告・活用
    uses: [patent-map, so-what-why-so, partner-search]
    output: 用途候補の一覧表と分布図、候補ごとの次の一手（試作、共同研究先への打診、侵害予防調査）
---
# 技術シーズの用途を探す流れ

## 概要

手元の技術（シーズ）が、まだ売っていないどの分野のどの課題に役立つかを、特許情報から探して候補を絞る流れである。骨組みは、世界知的所有権機関（WIPO）の特許ランドスケープ報告書（PLR: Patent Landscape Report）作成のガイドラインにある手順、つまり計画と範囲の決定、検索、データの整え、統計の分析、追加の分析、報告、評価の順に従う [S1]。用途探索に特有の工程（機能の言葉への言い換え、分野を限らない母集団、需要の裏取り）は、use-discovery の項目をもとにしたこのデータベースでの整理である。

## 使う場面

事業部や研究部門から「この技術を他に使えないか」と聞かれたときに使う。特許庁の IP ランドスケープ（IPL）の調査研究でも、新製品・サービスの検討や新規事業分野の探索は、企業が想定する主な活用場面に挙がっている [S2]。WIPO のガイドラインも、経験の無い技術分野へ入るとき、主な出願人・発明者・技術の下位区分を示せば、自前で開発するか外から技術を得るかの判断に使えるとしている [S1]。一方、用途がすでに決まっていて、その製品を売れるかだけを知りたいなら、この流れではなく侵害予防調査（fto-search）を行う。

## 工程

1. 目的設定: 誰が何を決めるために用途を探すのかを先に合意する（purpose-driven-analysis）。そのうえで技術を「何ができるか」の言葉に直し、用途の仮説を数個置く（hypothesis-driven-analysis）。製品名のままでは次の工程で他分野が拾えないので、言い換えができるまで進まない。
2. 母集団作成: 機能と効果の語で、分野を限らずに検索する（keyword-design）。文で入れる概念検索（semantic-search）で、他分野の言い回しを見つけて式に戻す。自社の用語だけで組むと、他分野の特許が抜け落ちる（keyword-bias）。
3. 前処理: 抜き取りで混入を読み、除外の条件と前後の件数を残す（noise-reduction、recall-precision）。WIPO のガイドラインも、精度のための人手の確認が要るかを、データの準備の段階で判断する項目に挙げている [S1]。
4. 分析（分ける）: 課題×解決手段の表（problem-solution-matrix）や、分類の共起（technology-convergence）、文書のクラスタ（embedding-clustering）で、特許を用途の候補ごとに束ねる。
5. 分析（並べる）: 候補ごとに件数、伸び（growth-rate）、主な出願人（applicant-ranking）、空白（whitespace-analysis）を並べる。空白は秘匿された技術や公開前の出願でも生じる（trade-secret-blindspot、publication-lag）。
6. 解釈: 需要を市場・論文・顧客の情報で確かめる（combining-nonpatent-info）。件数が多い用途は需要も競争も大きいかもしれず、件数だけで選ばない（count-is-not-value）。他社の権利が濃い用途は、侵害予防調査の要否を記す。
7. 報告・活用: 候補を 3〜5 件に絞り、図ごとに「だから何か」を書き（so-what-why-so）、次の一手を添える。組む相手を探すなら partner-search の流れへ渡す。

## 具体例

（架空の例）「薄くても水蒸気を通しにくい樹脂フィルム」を持つ素材メーカー。工程 1 で「来期に試作する用途を 2 つ選ぶ」と合意し、技術を「水蒸気の遮断」「薄膜」「曲げても割れない」に言い換える。工程 2〜5 で、食品包装・有機発光ディスプレーの封止・医療用の貼付材の 3 つの候補が見え、貼付材は件数が少ない。工程 6 で論文と市場の資料を当たると、貼付材は需要の記述があり空白は未開拓と読めた。結論は「封止と貼付材を試作、包装は競合が厚いため見送り」となる。

## 読み方と限界

この流れで言えるのは「特許に現れた課題と、その周りの出願の混み具合」までで、市場の大きさや売れるかは特許だけでは分からない。工程 6 を省くと、件数の多い用途か、空白の用途のどちらかに機械的に飛びつく。工程 1 の言い換えを省くと、母集団が自社の分野に閉じて、探索そのものが成り立たない。写真フィルムの技術を化粧品などへ広げた事例（fujifilm-tech-diversification）は、要素から用途への地図という考え方の参考になるが、特許分析で転用先を選んだ記録ではない。

## 関連

ユースケースは use-discovery、相手探しへの接続は partner-search。主な落とし穴は keyword-bias、trade-secret-blindspot、count-is-not-value。手順の元は wipo-plr-guidelines。
