---
id: patent-scope
title: '特許の広さ（特許スコープ）'
title_en: 'Patent Scope'
type: 指標
stage: [分析, 解釈]
purpose: [経営戦略, 研究開発, 投資・提携]
level: 実務
tags: [価値評価, 特許分類, 統計]
origin: 'Lerner（1994）。OECD が 2013 年に標準的な計算手順を整理'
related: [claim-count, ipc, family-size, forward-citations, classification-revision, count-is-not-value]
sources:
  - title: 'Lerner, "The Importance of Patent Scope: An Empirical Analysis", RAND Journal of Economics 25(2), 1994（EconPapers 書誌）'
    url: https://econpapers.repec.org/RePEc:rje:randje:v:25:y:1994:i:summer:p:319-333
    accessed: 2026-11-29
  - title: 'OECD, Measuring Patent Quality - Indicators of Technological and Economic Value（Squicciarini ほか, 2013）'
    url: https://www.oecd.org/en/publications/measuring-patent-quality_5k4522wkw1r8-en.html
    accessed: 2026-11-29
  - title: 'Marco, Sarnoff and deGrazia, Patent claims and patent scope, Research Policy 48(9), 103790, 2019（要旨）'
    url: https://doi.org/10.1016/j.respol.2019.04.014
    accessed: 2026-12-02
  - title: 'Marco, Sarnoff and deGrazia, Patent Claims and Patent Scope, USPTO Economic Working Paper No. 2016-04（Hoover IP2 Working Paper No. 16001、2016 年 8 月版）'
    url: https://www.hoover.org/sites/default/files/ip2-wp16001-paper.pdf
    accessed: 2026-12-02
  - title: 'UK Intellectual Property Office, The patent guide: A handbook for analysing and interpreting patent data（第 2 版、2015 年 9 月）'
    url: https://www.gov.uk/government/publications/the-patent-guide/the-patent-guide-a-handbook-for-analysing-and-interpreting-patent-data
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-12-02
relations:
  requires: [ipc]
  alternative_to: [claim-count]
  limited_by: [classification-revision, count-is-not-value]
method:
  questions: [その特許は技術的にどれだけ広い範囲にまたがるか, 技術的・市場的な価値が高い可能性があるか, 審査の間に請求項の広さはどれだけ狭まったか]
  input:
    required: [特許ごとの IPC コードの一覧]
    optional: [出願年と技術分野（規格化に使う）, 公開時と登録時の独立請求項の本文（請求項の言葉で測るとき）]
  output: [IPC の 4 桁サブクラスの種類数, 出願年・分野の最大値で割った 0〜1 の値, 最も短い独立請求項の語数と独立請求項の数（公開時と登録時、その差）]
  suitable_for: [価値の代理の一つとして質の指標に入れる, 同じ分野・同じ出願年の中での比較, 同じ庁の大量の出願で審査による請求項の変化を調べる研究]
  unsuitable_for: [実際の事業での使われ方の判断, 請求項の権利範囲の広さの判断, 化学と電気など分野をまたいだ比較, 庁・言語・翻訳をまたいだ請求項の長さや数の比較, 1 件ごとの特許の価値の判断]
  quality_checks: [分野と出願年を揃えて比べる, 年をまたぐときは分類の版の違いを補正する, 4 桁のサブクラスで数えているか確かめる, 請求項の長さや数を使うときは同じ庁・同じ言語に揃える]
  human_judgment: [広さの実体を請求項を読んで確かめる, 請求項の言葉による代理の指標を分析に使ってよいかの判断]
---
# 特許の広さ（特許スコープ）

## 定義

特許が技術的にどれだけ広い範囲にまたがるかを、その特許に付与された国際特許分類（IPC）の「異なる 4 桁のサブクラス」の数で表した指標である。式にすると、特許 P のスコープは「P に載っている IPC の 4 桁サブクラスの種類数」になる [S2]。同じサブクラスが何度出ても 1 と数える。Lerner が 1994 年に、IPC を使った広さの代理変数として提案した [S1]。

分類ではなく請求項の言葉から広さを測る代理の指標もある。Marco・Sarnoff・deGrazia は、独立請求項の長さと独立請求項の数の 2 つを、特許の広さの物差しとして提案した [S3]。長さは最も短い独立請求項の語数で、語が多いほど限定が多く、範囲は狭いとみなす。数は独立請求項の総数で、多いほど広いとみなす [S4]。

## 何が分かるか

Lerner は、米国のベンチャー資金を受けたバイオ企業 173 社・資金調達 535 回を調べ、特許の広さが平均で 1 標準偏差大きいと企業価値が約 21% 高い関係を見いだした。あわせて、同じ製品分野に代替策が多いほど、広い特許の価値は高くなるとも報告している [S1]。

OECD はこの考え方を引き継ぎ、サブクラス数が多いほど技術的・市場的な価値が高い可能性があるとみなして、特許の質の指標の 1 つに入れている [S2]。ただし、あくまで価値の代理であり、実際の事業での使われ方は反映しない [S2]。

請求項の長さと数は、公開時と登録時の両方で計算できるので、審査の間に広さがどう変わったかを大量の出願で追える。Marco らは米国特許商標庁（USPTO）のデータで、2 つの指標が維持年金の支払い・被引用数・付与された技術分類の数・新規性の指標といった、広さと関係するとされてきた値を説明できることを示して妥当性を確かめた [S4]。結果として、公開時に請求項が狭い出願ほど登録されやすく審査も短いこと、審査は請求項の広さを狭める方向に働き、審査が長いほど狭まり方が大きいことを報告している [S3]。2016 年の版では、審査の間に最も短い独立請求項に平均 45 語ほどが足され、独立請求項は平均 0.4 項減っていた [S4]。計算に使った請求項のデータは公開用のデータセットとして出すとしている [S3]。

## 計算のしかた

必要なデータは、特許ごとの IPC コードの一覧だけである。コードの先頭 4 文字（例: H01S）を取り出し、重複を除いて数える。OECD の手順では、欧州特許庁（EPO）の特許統計データベース（PATSTAT）を使い、出願年と技術分野ごとの最大値で割って 0〜1 に規格化する [S2]。分野と出願年を揃えて比べるのは、分野ごとに分類の付き方が違うためである。公的な無料の取得元としては、各国特許庁や欧州特許庁の公開データがある。

請求項の言葉で測るときは、独立請求項を取り出し、最も短い独立請求項の語数と、独立請求項の数を数える。公開時の請求項と登録時の請求項の両方で数えると、その差が審査による変化になる [S4]。

## 具体例

（架空の例）ある電池の特許に H01M と H01G と B60L の 3 つのコードが付いていれば、スコープは 3。同じ H01M の中で 5 つのコードが付いていても、サブクラスは 1 種類なのでスコープは 1 である。

OECD の集計では、2009 年の EPO 出願の平均値（規格化後）は 0.21 で、医薬が 0.31、制御技術が 0.29、バイオ技術が 0.26 と高かった [S2]。分野によって水準が違うことが分かる。

## 注意点

- 分類改訂の影響: 古い出願ほど IPC の版の違いで付与コードが多く、1990 年代末〜2000 年代前半の特許は 1 件あたり約 5 コードだったのに対し、2000 年代後半は約 2.5 コードに減った。このため、2000 年代半ばより前のスコープは過大に出やすい [S2]。年をまたぐ比較には補正か、版を揃えた再分類が要る。
- 大半の特許は 1 つのサブクラスにしか属さず、化学だけは 2 つ以上にまたがる特許が多い [S2]。化学と電気を同じ尺度で比べると誤る。
- 7 桁（グループ）まで細かくすると、分類の階層の作りが分野で違うため、特定の分野に有利な偏りが出る。OECD は 4 桁の利用を採った [S2]。
- 分類は審査官や出願人の付与の癖に左右される。広く見えるのは、請求項が広いのではなく、用途を多めに書いただけかもしれない。広さの実体は請求項の読みで確かめる。
- 請求項の長さや数を代理に使うことには、英国知的財産庁（UK IPO）の手引きが強い注意を示している。同じファミリーの 4 件で請求項の数に相関が無かった例を挙げ、請求項を数える分析はすべきでないとし、独立請求項の数を数えることにも意味は無いとする。長さも、書き方や外国出願の翻訳、庁や審査官が認める書き方で変わるので不適切だとしている [S5]。研究で使われる代理の指標 [S3] と、実務の分析で 1 件ずつの価値を語ることは分けて考え、使うなら同じ庁・同じ言語・同じ時期の大量の出願の比較にとどめる。

## 関連

請求項の数（claim-count）は、権利の広さを別の角度から見る指標である。分類の体系は ipc、版の違いは classification-revision、地理的な広さは family-size、技術的な影響の広がりは forward-citations を参照。件数や指標の高さを価値と同一視しない点は count-is-not-value にまとめている。
