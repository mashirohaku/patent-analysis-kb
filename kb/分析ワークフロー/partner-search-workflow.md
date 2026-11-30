---
id: partner-search-workflow
title: 提携先・共同研究先を探す流れ
title_en: Workflow for Finding Partners and Research Collaborators
type: 分析ワークフロー
stage: [目的設定, 母集団作成, 前処理, 分析, 解釈, 報告・活用]
purpose: [投資・提携, 事業開発, 研究開発]
level: 実務
tags: [提携, 研究開発, 新規事業, 競合分析, 母集団]
origin: WIPO 特許ランドスケープ報告書作成のガイドライン（2015 年）の作成手順を、提携先の探索に合わせてこのデータベースで組み直したもの
related: [partner-search, applicant-change, publication-lag, count-is-not-value, wipo-plr-guidelines, jpo-ipl-study-2020]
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
  limited_by: [applicant-change, publication-lag, count-is-not-value]
  validated_by: [wipo-plr-guidelines, jpo-ipl-study-2020]
steps:
  - name: 足りない機能と、相手との関わり方を決める
    stage: 目的設定
    uses: [purpose-driven-analysis, combining-nonpatent-info]
    output: 足りない機能の記述、関わり方（技術導入・共同研究・出資）、相手の条件（外す相手、国、組織の種類）
    gate: 欲しい機能が製品名でなく機能の言葉で書け、関わり方と外す相手（直接の競合を外すか など）が依頼者と合意できている
  - name: 欲しい機能を持つ特許の母集団を作る
    stage: 母集団作成
    uses: [keyword-design, classification-keyword-combination, citation-search]
    output: 母集団と検索の記録
  - name: 出願人を名寄せし、現在の権利者をそろえる
    stage: 前処理
    uses: [applicant-name-normalization, noise-reduction]
    output: 出願時の名義と現在の権利者を分けた名寄せの対応表
  - name: 候補の組織を挙げる
    stage: 分析
    uses: [applicant-ranking, growth-rate, rta]
    output: 候補一覧（件数、直近の伸び、その技術への特化の度合い）
  - name: 既存の提携と人のつながりを見る
    stage: 分析
    uses: [co-applicant-network, inventor-analysis, citation-analysis]
    output: 候補ごとの共同出願の相手、中心の発明者の所属、引用でつながる組織
  - name: 競合か補完か、組める相手かを判断する
    stage: 解釈
    uses: [claim-analysis, legal-status-search, patent-vs-business-reality]
    output: 候補ごとの評価（補完の度合い、競合の度合い、既存の提携、権利の状態、事業の実態）
    gate: 上位の候補それぞれについて、自社と競合か補完かを請求項と事業の情報で説明でき、既存の提携の有無を確かめてある。できなければ候補を挙げる工程に戻り、候補を入れ替える
  - name: 候補を絞り、打診の順番と関わり方を報告する
    stage: 報告・活用
    uses: [so-what-why-so, university-tech-transfer]
    output: 候補 5〜10 件の一覧（強い技術、直近の動き、競合か補完か、推奨する関わり方）と打診の順番
---
# 提携先・共同研究先を探す流れ

## 概要

自社に足りない技術を持つ相手、または自社の技術を伸ばしてくれる相手を、特許情報から挙げて絞る流れである。骨組みは、世界知的所有権機関（WIPO）の特許ランドスケープ報告書（PLR: Patent Landscape Report）作成のガイドラインにある手順（計画と範囲の決定、検索、データの整え、統計の分析、追加の分析、報告、評価）に従う [S1]。ガイドラインは追加の分析の例に、引用と共同発明者のネットワークを挙げている [S1]。名寄せから競合か補完かの判断までの組み方は、partner-search の項目をもとにしたこのデータベースでの整理である。

## 使う場面

「この機能を持つ会社か大学と組みたい」「技術を導入できる相手を知りたい」という依頼に使う。WIPO のガイドラインは、技術移転やライセンスを考える組織が、ある分野に誰が投資してきたかを知るために PLR を使うと説明している。数年前から投資してきた相手ほど、新しい技術の話を聞き、取得やライセンスに応じやすいとも述べる [S1]。特許庁の IP ランドスケープ（IPL）の調査研究では、企業の合併・買収（M&A）や協業先の発掘での活用が有効だという声が、ヒアリングで複数の企業から出た [S2]。相手がすでに 1 社に決まっていて、その会社の権利の強さとリスクを知りたいなら、この流れではなく ip-due-diligence-workflow を使う。

## 工程

1. 目的設定: 足りない機能を言葉で書き、技術導入・共同研究・出資のどれかを決める（purpose-driven-analysis）。関わり方で、探す相手の種類（企業か大学か）と範囲が変わる。特許で答える部分と、IR・論文で確かめる部分もここで分ける（combining-nonpatent-info）。
2. 母集団作成: 機能の語と分類で集める（keyword-design、classification-keyword-combination）。代表的な特許から引用と被引用をたどると、言葉の違う相手も拾える（citation-search）。
3. 前処理: 名寄せをして、出願時の名義と現在の権利者を分ける（applicant-name-normalization）。譲渡や合併で名義が変わると、相手を取り違える（applicant-change）。
4. 分析（挙げる）: 出願人のランキング（applicant-ranking）に、直近の伸び（growth-rate）と特化の度合い（rta）を足す。件数の多さは組みやすさでも価値でもない（count-is-not-value）。直近の 1〜2 年は公開前で見えない（publication-lag）。
5. 分析（つながり）: 共同出願の網（co-applicant-network）で既存の提携を、発明者（inventor-analysis）で中心になる研究者の所属を見る。
6. 解釈: 請求項を読んで、相手の技術が自社と同じ方式（競合）か、別の部分を埋めるもの（補完）かを判断する（claim-analysis）。権利の状態も確かめる（legal-status-search）。WIPO のガイドラインのとおり、ライセンス契約は秘匿されることが多く、特許情報からはほとんど分からない [S1]。既存の独占的な契約の有無は、打診の場で確かめる事項として残す。
7. 報告・活用: 候補を 5〜10 件に絞り、関わり方と打診の順番を付ける。大学が相手なら、技術移転の窓口の流れ（university-tech-transfer）に渡す。

## 具体例

（架空の例）電池メーカーが「電池の発熱を抑える材料の評価技術」を外から得たい。工程 1 で共同研究と決め、直接の競合の電池メーカーは外す。工程 4 で材料メーカー 2 社、計測機器メーカー 1 社、大学 2 校が残る。工程 5 で材料メーカーの 1 社は競合と共同出願が多いと分かり、工程 6 で優先を下げる。計測機器メーカーは請求項が測定の装置で、自社の材料技術と重ならない補完の関係と読めた。結論は「計測機器メーカーと大学 1 校に先に打診」となる。

## 読み方と限界

この流れで分かるのは、特許に現れた技術の持ち方と、公開された共同出願の関係までである。相手が提携に前向きか、すでに結んだ契約に縛られていないかは分からない。工程 3 を省くと順位が崩れて候補を取り違え、工程 6 を省くと、強い権利を持つ競合を提携先として推してしまう。

## 関連

ユースケースは partner-search と university-tech-transfer。用途から相手探しへ進むなら use-discovery-workflow の後に使う。主な落とし穴は applicant-change、publication-lag、count-is-not-value。手順と活用場面の元は wipo-plr-guidelines と jpo-ipl-study-2020。
