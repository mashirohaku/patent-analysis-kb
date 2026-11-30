---
id: competitor-strategy-workflow
title: 競合の技術戦略を読む流れ
title_en: Competitor Technology Strategy Analysis Workflow
type: 分析ワークフロー
stage: [目的設定, 母集団作成, 前処理, 分析, 解釈, 報告・活用]
purpose: [経営戦略, 事業開発, 研究開発]
level: 実務
tags: [競合分析, 出願動向, 経営判断, データ整備, 可視化]
origin: WIPO 特許ランドスケープ報告書作成のガイドライン（2015 年）の競合の監視とデータ準備の記述、特許庁の IP ランドスケープの定義（2021 年公表）をもとに、このデータベースの項目で組んだ整理
related: [competitor-benchmarking, ip-landscape, wipo-plr-guidelines, jpo-ipl-study-2020, confirmation-bias, keyword-bias, applicant-change, family-double-counting, count-is-not-value, trade-secret-blindspot, publication-lag]
sources:
  - title: WIPO, Guidelines for Preparing Patent Landscape Reports（WIPO 刊行物 946、2015 年、PDF）
    url: https://www.wipo.int/edocs/pubdocs/en/wipo_pub_946.pdf
    accessed: 2026-11-30
  - title: 商事法務ポータル SH3626「経営戦略に資する知財情報分析・活用に関する調査研究」報告書を公表（2021 年 5 月）
    url: https://portal.shojihomu.jp/archives/33025
    accessed: 2026-11-30
  - title: WIPO Manual on Open Source Patent Analytics, Introduction（オンライン版）
    url: https://wipo-analytics.github.io/manual/introduction.html
    accessed: 2026-11-30
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-30
relations:
  limited_by: [confirmation-bias, keyword-bias, applicant-change, family-double-counting, count-is-not-value, trade-secret-blindspot, publication-lag]
  validated_by: [wipo-plr-guidelines, jpo-ipl-study-2020]
steps:
  - name: 決める人と判断の選択肢を確かめ、比べる相手・技術範囲・仮説を決める
    stage: 目的設定
    uses: [purpose-driven-analysis, hypothesis-driven-analysis]
    output: 比べる 3〜10 社、技術範囲、判断の選択肢、確かめる仮説と「どうなれば誤りか」の 1 枚
    gate: 判断の選択肢と比べる相手（グループ会社を含めるか）が決まり、仮説ごとに反証の条件を書いた。決まらなければ進まない
  - name: 技術範囲の母集団をつくり、そこから競合の出願群を切り出す
    stage: 母集団作成
    uses: [classification-keyword-combination, keyword-design, noise-reduction, search-strategy-documentation]
    output: 技術範囲の母集団と、各社の出願群、検索式の記録
  - name: 出願人をグループ単位にそろえ、ファミリーにまとめる
    stage: 前処理
    uses: [applicant-name-normalization, family-aggregation, bibliographic-data-cleansing, legal-status-search]
    output: 名寄せの対応表（出願時の名義と現在の権利者を分ける）と、ファミリー単位のデータ表
    gate: 上位の各社の名寄せを人手で確かめ、合併・買収・譲渡の扱いを記録した
  - name: 規模・伸び・得意分野・出願先の国を同じ物差しで比べる
    stage: 分析
    uses: [applicant-ranking, filing-trend, rta, portfolio-analysis, family-analysis]
    output: 社別の推移、社×技術分野の表（件数と RTA）、バブルチャート、出願先の国の比較
  - name: 連携・発明者・主要特許の中身から、動き方を読む
    stage: 分析
    uses: [co-applicant-network, inventor-analysis, forward-citations, claim-analysis]
    output: 連携先と発明者チームの変化、各社の主要特許の一覧（権利者・発明者・年・満了・被引用・区分・請求項の要約）
  - name: 製品・投資・提携の発表と突き合わせ、各社の技術戦略を読む
    stage: 解釈
    uses: [combining-nonpatent-info, patent-vs-business-reality, so-what-why-so, quantitative-qualitative]
    output: 社ごとの読み（注力・参入・撤退・提携）と、根拠の強さ（特許のみ／特許以外でも確認／仮説）
    gate: 各社の読みに特許の根拠と特許以外の根拠がそろうか、そろわないものは仮説と明記した。仮説に反する事実も探した。崩れたら工程 1 の仮説に戻る
  - name: 自社の打ち手として報告し、競合の新しい出願の監視に移す
    stage: 報告・活用
    uses: [sdi-monitoring, search-strategy-documentation]
    output: 結論の 1 枚、社別の打ち手、方法と限界の節、監視に登録する式
---
# 競合の技術戦略を読む流れ

## 概要

名指しした競合が、どの技術に、どれだけ、いつから力を入れ、どこへ向かおうとしているかを特許から読み、自社の打ち手に結ぶ流れである。世界知的所有権機関（WIPO）の特許ランドスケープ報告書のガイドラインは、競合の監視を企業の主な用途に挙げ、特許から相手の専門性の水準・時期・投資が分かるとする [S1]。特許庁の調査研究は、知財情報を経営・事業の情報と合わせて分析し、結果を経営者と共有することを IP ランドスケープ（IPL）と定義した [S2]。本項はこの 2 つを、このデータベースの項目で 7 工程に組んだ整理である。

## 使う場面

- 経営層が、競合 A 社の新しい事業の方向を、発表より早くつかみたいとき
- 事業部が、自社が勝つ分野と負ける分野を競合と並べて知りたいとき
- 研究開発部門が、競合の主要特許と発明者チームの動きを知りたいとき

分野全体の担い手を洗い出したいだけなら、技術の動向をつかむ流れのほうが向く。相手を名指しできない段階でこの流れに入ると、比べる相手の選び方で結論が決まってしまう。

## 工程

1 目的設定。誰が何を決めるか（例: 対抗投資・提携・撤退）を確かめ、比べる相手と技術範囲、確かめたい仮説を書く。ガイドラインは、競合が関心分野に権利を持つか、何件・どの側面かを最初の問いとして挙げる [S1]。落とし穴は結論ありきの分析（confirmation-bias）で、仮説ごとに「どうなれば誤りか」を先に書く。

2 母集団作成。社名だけで集めず、技術範囲の母集団を作ってから社ごとに切り出す。こうすると全体に占める割合が出せる。落とし穴はキーワードの偏り（keyword-bias）で、独自の用語で書く会社が小さく見える。

3 前処理。出願人の表記をそろえ、グループ単位にまとめる。ガイドラインは、合併・買収を反映したまとめには外部の出来事の知識と追加の調べが要るとし [S1]、WIPO の分析マニュアルも、出願人と発明者の名前の整理を主な作業に挙げている [S3]。落とし穴は譲渡・合併・子会社で出願人が変わること（applicant-change）。ファミリーのまとめ方にも注意が要り、広い定義でまとめると企業の投資量を小さく見せることがある、とガイドラインは述べる [S1]。落とし穴はファミリーの二重計上（family-double-counting）。上位社の名寄せを目で確かめるまで次へ進まない。

4 分析（規模と重点）。出願人ランキングと推移で規模と伸びを見て、顕示技術優位（RTA: Revealed Technological Advantage）で得意分野の偏りを見る。バブルチャートで件数と質を 1 枚にし、出願先の国から重視する市場を読む。落とし穴は件数は価値ではない（count-is-not-value）。

5 分析（動き方と中身）。共同出願の相手や発明者チームの変化から、自前か連携か、人の移動があったかを読む。ガイドラインは、特に重要な特許を権利者・発明者・年・満了日・被引用数・引用した企業・区分・第 1 請求項の要約で表にするよう示す [S1]。

6 解釈。特許の動きを、製品発表・設備投資・提携の発表と時期をそろえて並べ、社ごとに「注力・参入・撤退・提携」の読みを書く。落とし穴は秘匿された技術は見えないこと（trade-secret-blindspot）と、出願から公開までの空白（publication-lag）で、出願が少ない・直近で減ったことを、関心が無いとは読まない。反証が見つかれば工程 1 の仮説に戻る。

7 報告・活用。結論を 1 枚にし、社別の打ち手と、方法・限界を添える。ガイドラインは、競合の新しい出願を見張る監視を報告の種類の一つに挙げる [S1]。この流れの式をそのまま監視に登録し、次からは差分で読む。

## 具体例

（架空の例）工作機械メーカーの経営会議が「主軸の冷却で競合 4 社にどう向き合うか」を決めたい。工程 1 で仮説「B 社は冷却から撤退しつつある」を置き、反証の条件を「直近 3 年でも出願が続き、主要な発明者が残っている」とする。工程 3 で、B 社の出願が 2022 年から子会社の名義に移っていたと分かり、まとめ直すと件数は減っていなかった。工程 5 で、その子会社が大学と共同出願を始めたことも見えた。工程 6 で、子会社の設立の発表と並べ、読みを「撤退ではなく、子会社に移して大学と組み直した」に改める。報告は「B 社は手を引いていない。自社は同じ大学の別の研究室との連携を先に検討する」とし、子会社の名義を監視の式に加える。

## 読み方と限界

この流れで言えるのは、公開された出願から見た競合の技術活動の重点と変化である。売上や事業の成否、出願しない技術の強さは言えない。工程 3 を省くと社別の件数がそのまま崩れ、工程 6 を省くと件数の順位を脅威の順位と読み違える。特許庁の調査研究の解説では、IPL を合併・買収や協業先の発掘に使うことへの期待が高いと報告されている [S2]。この流れの結果は、そうした判断の入口にとどまり、相手の権利の有効性や範囲の確定には権利状況調査とクレームの精読が別に要る。工程の組み合わせはこのデータベースでの整理である。

## 関連

ユースケースは競合ベンチマーク（competitor-benchmarking）と IP ランドスケープ（ip-landscape）。手順の根拠は WIPO 特許ランドスケープ報告書作成のガイドライン（wipo-plr-guidelines）と、特許庁の調査研究（jpo-ipl-study-2020）。落とし穴は本文の各工程に挙げたもの。
