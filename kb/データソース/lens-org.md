---
id: lens-org
title: The Lens
title_en: The Lens
type: データソース
stage: [母集団作成, 分析]
purpose: [研究開発, 事業開発, 政策, 知財実務]
level: 実務
tags: [母集団, 引用, 非特許文献, 可視化]
origin: Cambia が開発し、2026 年 6 月 1 日に非営利団体 The Lens Limited へ事業を移管
related: [non-patent-literature-search, citation-analysis, patentscope, google-patents, ip-landscape]
sources:
  - title: The Lens について（公式サイト）
    url: https://about.lens.org/
    accessed: 2026-11-29
  - title: The Lens 利用条件（公式サイト）
    url: https://about.lens.org/policies/
    accessed: 2026-11-29
  - title: The Lens 構造化検索画面（公式サイト）
    url: https://www.lens.org/lens/search/patent/structured
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# The Lens

## 概要

The Lens は、特許と学術文献を同じ場所で検索・分析できる、非営利の運営によるサービスである。公式ページによれば、学術文献は 2 億件を超え、特許は 100 以上の国・地域の文書を収録する [S1]。同ページには、2026 年 6 月 1 日に、開発元の Cambia が事業と資産をオーストラリアの新しい非営利団体 The Lens Limited に売却したとの記載がある [S1]。

特許と論文を引用でつなぐ点が、他の無料データベースとの違いである。

## できること

公式のページに挙がっている機能は次のとおりである [S1][S3]。

- 特許の検索・分析（ブール検索、構造化検索、分類検索、絞り込み）
- 学術文献の検索・分析と、特許検索との切り替え
- PatCite：論文と特許の引用関係を示し、研究者や共同研究者を見つける
- PatSeq：特許に含まれる DNA・RNA・タンパク質の配列を検索・分析する
- In4M：引用を基にした指標で機関の影響力をランキングする
- API と一括データ：プログラムによるアクセスと一括ダウンロード

検索結果の画面から「Explore Citations」のタブで引用関係を確かめられ、分析ダッシュボードも使える [S3]。

## 使いどころ

大学や研究機関が、自分たちの論文がどの企業の特許に引用されているかを見る場面に向く。たとえば、あるバイオ技術の論文について PatCite で引用する特許を調べ、事業化を検討する企業を探す、といった使い方がある。この発想は、非特許文献調査（non-patent-literature-search）や引用分析（citation-analysis）とつながる。

配列を含む特許（バイオ医薬など）の調査では PatSeq が独自の強みになる [S1]。

## 使い方の例

1. 構造化検索で、タイトルや要約の語、分類、出願人を組み合わせて検索する。
2. 結果を絞り、分析ダッシュボードで年や出願人ごとの分布を見る。
3. 保存・通知などを使うときは、アカウントを作ってサインインする [S3]。

## 注意点

- 料金・利用条件に注意する。匿名で最大 1,000 件の記録とメタデータをエクスポートでき、個人の無料アカウントでは保存クエリやアラートなどが使えるが、対象は個人的な非商用利用に限られる。商用の利用は、契約または購読が必要である [S2]。業務での利用前に、条件を英語版の規約で確かめる [S2]。
- データの再配布は、帰属表示（Data Sourced from The Lens など）と Lens ID の保持を条件に認められる。自動クローラーによる継続的なスクレイピングは禁止されている [S2]。
- 2026 年 6 月の運営移管に伴い、規約が更新されている。今後も変わりうる [S2]。
- 日本の公報の収録の深さや更新の遅れは未確認である（未検証）。日本の権利状況の確認には、J-PlatPat（j-platpat）を使う。
