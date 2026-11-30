---
id: ip-due-diligence-workflow
title: M&A・投資の対象の知財を評価する流れ
title_en: Workflow for IP Due Diligence in M&A and Investment
type: 分析ワークフロー
stage: [目的設定, 母集団作成, 前処理, 分析, 解釈, 報告・活用]
purpose: [投資・提携, 経営戦略, 知財実務]
level: 応用
tags: [M&A, 権利情報, 価値評価, 競合分析, 提携]
origin: 特許庁「知的財産デュー・デリジェンス標準手順書及び解説」（2018 年）の作業の順と、WIPO 特許ランドスケープ報告書作成のガイドライン（2015 年）を、特許情報で受け持つ部分に絞ってこのデータベースで組み直したもの
related: [ma-due-diligence, startup-evaluation, applicant-change, count-is-not-value, trade-secret-blindspot, wipo-plr-guidelines]
sources:
  - title: 特許庁「知的財産デュー・デリジェンス標準手順書及び解説」（2018 年 3 月、IP BASE 掲載の PDF）
    url: https://ipbase.go.jp/learn/content/due-diligence2/pdf/due_diligence.pdf
    accessed: 2026-11-30
  - title: WIPO Guidelines for Preparing Patent Landscape Reports（WIPO Publication 946、2015 年、PDF）
    url: https://www.wipo.int/edocs/pubdocs/en/wipo_pub_946.pdf
    accessed: 2026-11-30
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-30
relations:
  limited_by: [applicant-change, count-is-not-value, trade-secret-blindspot]
  validated_by: [wipo-plr-guidelines]
steps:
  - name: 取引の型と重要な前提条件を確かめ、調べる範囲を決める
    stage: 目的設定
    uses: [purpose-driven-analysis, hypothesis-driven-analysis]
    output: 取引の型（出資・提携・買収）、重要な前提条件、調べる事業・製品と期限、特許情報で答える部分と開示資料・専門家に回す部分の分担
    gate: 重要な前提条件（例 中核技術が特許で守られていること）が具体的な文で書け、期限と費用の中で調べる範囲が依頼者と合意できている
  - name: 対象会社の特許を名義・発明者・技術から洗い出す
    stage: 母集団作成
    uses: [applicant-name-normalization, patent-family-search, classification-keyword-combination]
    output: 対象会社グループ名義の特許一覧（ファミリー単位、発明者名と技術分類で補ったもの）
  - name: 権利の状態・残り期間・帰属をそろえる
    stage: 前処理
    uses: [legal-status-search, patent-renewal, family-analysis]
    output: 番号・状態（登録・係属・消滅）・満了見込み・出願国・現在の権利者の表
  - name: 中核技術と請求項を対応させ、権利の強さを見る
    stage: 分析
    uses: [claim-analysis, prosecution-history-analysis, patent-scope, forward-citations]
    output: 中核技術×請求項の対応表と、権利の広さ・審査経過・被引用の所見
  - name: 競合・自社との重なりと補い合いを見る
    stage: 分析
    uses: [applicant-ranking, problem-solution-matrix, fto-search]
    output: 対象会社・競合・自社の技術別の比較表と、抵触の疑いがある他社特許の候補
  - name: 発見事項をリストにし、前提条件への影響を評価する
    stage: 解釈
    uses: [patent-vs-business-reality, so-what-why-so]
    output: 発見事項ごとのリスクの高・中・低、対応策の案、公開情報で確認できなかった事項
    gate: 各発見事項がどの前提条件に効くかを説明でき、公開情報で確かめた範囲と確かめられなかった範囲が分けてある。足りなければ追加の開示を求め、洗い出しから中核技術の確認までの工程に戻る
  - name: 報告し、開示の要請と契約での手当てにつなぐ
    stage: 報告・活用
    uses: [search-strategy-documentation, ma-due-diligence]
    output: 要約つきの報告書（確認できた事項・できなかった事項、追加で開示を求める資料、契約で手当てする点）と調査の記録
---
# M&A・投資の対象の知財を評価する流れ

## 概要

出資・提携・企業の合併や買収（M&A）の前に、対象会社の特許を公開情報で調べ、取引の前提を支えるか、崩すリスクが無いかを評価する流れである。知財デューデリジェンス（知財 DD）の作業の順は、特許庁の標準手順書に従う。手順書は、対象会社と事業の事前検討、調査対象の特定、調査方針の立案、資料開示の要請、調査の実施の 5 つの作業を示し、事前検討には一般の公開資料を、調査の実施には外部のデータベースの調査を含めている [S1]。そのうち特許情報で受け持つ部分の工程の分け方は、世界知的所有権機関（WIPO）の特許ランドスケープ報告書作成のガイドラインを当てた、このデータベースでの整理である [S2]。

## 使う場面

対象会社が決まり、その技術と権利が取引の価格や条件に効くときに使う。手順書は、DD の目的を、対象会社が事業を続けるうえで大きなリスクを抱えていないか、技術や将来性の価値が投資額に見合うか、の 2 点を確かめることと整理している [S1]。WIPO のガイドラインも、買収や合併の判断で技術の重なりを確かめ、両社が補い合う関係か、重複する関係かを見る使い方を挙げている [S2]。候補がまだ決まっていない段階なら、partner-search-workflow で相手を絞ってから使う。

## 工程

1. 目的設定: 取引の型と、取引の前提になる最低限の条件（重要な前提条件）を確かめる（purpose-driven-analysis）。手順書は、DD には費用と時間の制約があり、期間は 1〜2 か月と短いことが多いため、調べる範囲を絞る必要があるとしている [S1]。前提条件ごとに「崩れるならこう見える」という仮説を置く（hypothesis-driven-analysis）。
2. 母集団作成: 対象会社と子会社の名義を名寄せし（applicant-name-normalization）、発明者名と技術分類で取りこぼしを補う。ファミリーで束ねる（patent-family-search）。名義の変更は公報に出ないことがある（applicant-change）。
3. 前処理: 権利の状態と残り期間をそろえる（legal-status-search、patent-renewal）。WIPO のガイドラインは、登録特許を、権利が生きているものと放棄・無効になったものに分けることを勧め、大きな投資が絡むなら専門家に確かめるよう述べている [S2]。
4. 分析（強さ）: 中核技術と請求項を対応させ（claim-analysis）、審査経過で範囲が狭まっていないかを見る（prosecution-history-analysis）。件数が多いことは強さの裏付けにならない（count-is-not-value）。
5. 分析（位置）: 対象会社・競合・自社の技術を同じ表に並べ、補い合うか重なるかを見る（problem-solution-matrix）。他社特許との抵触は侵害予防調査（fto-search）に分ける。手順書は、網羅的な侵害予防調査をスタートアップに求めるのは非常に難しいと注意している [S1]。
6. 解釈: 発見事項が前提条件をどれだけ妨げるかで評価する。手順書は、リスクの高低に画一の基準は無いとし、高なら取引の中止や価格・手法の変更、中なら契約での手当て、低なら統合作業（PMI: Post-Merger Integration）での対応、という対応策の例を示す [S1]。出願の少なさを弱さと読まない（trade-secret-blindspot）。
7. 報告・活用: 確認できた事項とできなかった事項を分けて書き、追加で開示を求める資料と、契約で手当てする点につなぐ。検索の式と取得日を残す（search-strategy-documentation）。

## 具体例

（架空の例）化学メーカーが、水処理用の分離膜を開発するスタートアップへの出資を検討する。工程 1 で「中核の膜材料の組成が特許で守られていること」を前提条件にする。工程 2〜3 で 12 ファミリーが見つかり、うち 2 件は創業者の個人名義のままだった。工程 4 で中核の 1 件は審査で請求項が狭まっていた。工程 6 で、名義は契約で移転を約束させる「中」、範囲の狭さは価格に反映する「中」と評価し、工程 7 で職務発明の規程と既存のライセンス契約の開示を求める。

## 読み方と限界

公開情報で分かるのは、名義・権利の状態・請求項・出願の動きまでである。WIPO のガイドラインのとおり、ライセンス契約は秘匿されることが多く、特許情報からはほとんど分からない [S2]。契約・職務発明・営業秘密・係争の確認は開示資料と専門家に委ね、結論には「公開情報で確かめた範囲」と書く。工程 3 を省くと、消滅した特許や他社へ移った特許を資産に数えてしまう。

## 関連

ユースケースは ma-due-diligence と startup-evaluation。主な落とし穴は applicant-change、count-is-not-value、trade-secret-blindspot。工程の分け方の元は wipo-plr-guidelines。特許の取得を目的にした買収の事例は google-motorola-acquisition。
