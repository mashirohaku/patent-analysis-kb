---
id: ipc
title: 国際特許分類 IPC
title_en: International Patent Classification (IPC)
type: 検索技法
stage: [母集団作成]
purpose: [知財実務, 研究開発, 経営戦略]
level: 入門
tags: [特許分類, 母集団]
origin: ストラスブール協定（1971 年）、WIPO が管理
related: [cpc, fi-fterm, keyword-design, classification-keyword-combination, classification-revision]
sources:
  - title: WIPO 国際特許分類（IPC）のページ
    url: https://www.wipo.int/en/web/classification-ipc
    accessed: 2026-11-29
  - title: 国立国会図書館 リサーチ・ナビ（FI・F タームの解説。IPC の版にも言及）
    url: https://ndlsearch.ndl.go.jp/rnavi/stm/post_398
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  alternative_to: [cpc, fi-fterm]
  complements: [keyword-design]
  precedes: [classification-keyword-combination]
  limited_by: [classification-revision]
method:
  questions: [国をまたいで同じ技術の文献をどの記号で拾うか, キーワードで拾った母集団に漏れはないか, 技術分野ごとに出願はどう推移しているか]
  input:
    required: [代表特許 3〜5 件に付いている IPC]
    optional: [公式サイトの検索や IPCCAT で探した候補記号, 掛け合わせるキーワードの式]
  output: [候補記号の一覧, 記号だけの式と記号×キーワードの式の件数の比較, 検索式に使った IPC の版の記録]
  suitable_for: [国をまたいだ母集団づくり, 技術分野別の出願動向を見るときの軸, キーワードで拾った母集団の漏れの確認]
  unsuitable_for: [日本の公報や欧米の公報の細かな切り分け, 記号ごとの件数を足した合計の件数]
  quality_checks: [上位のグループも併せて検索し件数の差を見る, 版の違う年代を同じ記号で比べていないか確かめる, 複数の記号の件数を足して二重計上していないか確かめる]
  human_judgment: [代表特許の選び方, 階層のどこまで絞るか, 漏れとノイズの判断]
---
# 国際特許分類 IPC

## 概要

国際特許分類（IPC: International Patent Classification）は、特許と実用新案の文献を技術分野ごとに分ける世界共通の体系である。1971 年のストラスブール協定にもとづき、記号は言語に依存しないため、どの国の公報でも同じ記号で技術を引ける [S1]。キーワードが言語や言い回しで揺れるのに対し、分類は「同じ技術には同じ記号」という安定した手がかりになる。

## 使う場面

- 国をまたいだ母集団づくり（日本語・英語・中国語の公報を同じ記号で拾う）
- 技術分野別の出願動向を見るときの軸（分類ごとの件数推移）
- キーワードで拾った母集団の漏れを、分類側から確かめるとき

## 進め方

1. 調べたい技術の代表的な特許を 3〜5 件見つけ、付いている IPC を読む（入力: 代表特許、出力: 候補記号の一覧）。
2. 記号を、サブクラス（例の 4 桁、A01B のような形）→メイングループ→サブグループと下りながら絞る。階層は、セクション（A〜H）・クラス・サブクラス・グループの順に細かくなる（未検証）。分類の公式サイトの検索機能や、分類付与を支援するツール（IPCCAT）で候補を探せる [S1]。
3. 狭い記号だけに頼らず、上位のグループも併せて検索し、件数の差を見る。
4. 記号だけの検索式と、記号×キーワードの検索式で件数を比べ、漏れとノイズを判断する（[classification-keyword-combination] を参照）。
5. 検索式に使った IPC の版を記録する。

## 具体例

（架空の例）リチウムイオン電池の電極に関する母集団をつくる。代表特許 4 件に H01M の記号が多く付いていたので、H01M 全体で検索し、件数が多すぎれば電極に当たるグループへ絞る。次に、電池以外の用途で H01M が付く文献（燃料電池など）をキーワードで除く。

## 読み方と限界

- 版は毎年 1 月 1 日に新しくなり、「IPC-2026.01」のように年と「.01」で表す [S1]。過去の公報に付いた記号は、その時点の版のまま残る場合と、後から付け直される場合がある（未検証）。古い年代と新しい年代を同じ記号で比べるときは、版の違いに注意する（落とし穴は [classification-revision]）。
- IPC は国際共通の分だけ粗い。日本の公報を細かく引くなら FI、欧米を含めるなら CPC が細かい [S2]。
- 1 件の特許に複数の記号が付くため、記号ごとに件数を足すと二重計上になる。

## 関連

[cpc] は IPC を土台に欧米の庁が細分化した体系、[fi-fterm] は日本の特許庁が IPC を土台に作った体系。どれも目的は同じで、細かさと対象国が違う。
