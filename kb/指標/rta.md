---
id: rta
title: 顕示技術優位（RTA）
title_en: Revealed Technological Advantage
type: 指標
stage: [分析, 解釈]
purpose: [経営戦略, 政策, 研究開発]
level: 応用
tags: [統計, 競合分析, 出願動向, 政策]
origin: Soete と Wyatt（1983）
related: [applicant-ranking, portfolio-analysis, hhi, count-is-not-value, country-filing-differences]
sources:
  - title: Soete & Wyatt (1983) The use of foreign patenting as an internationally comparable science and technology output indicator, Scientometrics 5
    url: https://link.springer.com/doi/10.1007/BF02097176
    accessed: 2026-11-29
  - title: OECD Science, Technology and Industry Outlook - Revealed technology advantage in selected fields
    url: https://oecd-ilibrary.org/science-and-technology/data/oecd-science-technology-and-industry-outlook/revealed-technology-advantage-in-selected-fields_data-00673-en
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  limited_by: [count-is-not-value, country-filing-differences]
method:
  questions: [この国・企業はどの技術分野に偏って出願しているか, 得意な分野と手薄な分野はどこか]
  input:
    required: [主体（国・出願人）ごと・技術分野ごとの特許件数]
    optional: [ファミリーの情報（同じ出願の重複を除く）, 分野の対応表]
  output: [主体×分野の RTA の表, 1 を境にした得意・手薄の読み分け]
  suitable_for: [件数の大小によらない構成の偏りの比較, 小さな主体が特化している分野の発見]
  unsuitable_for: [件数が少ない主体や分野の偏りの断定, 市場の大きさと切り離した技術力の比較]
  quality_checks: [最低件数の足切りか複数年の合算を入れる, 分類の粒度で結論が変わらないか確かめる, 平均や回帰には対称にする変換を使う]
  human_judgment: [技術分野の分類の粒度の選び方, 出願制度や出願先の違いの混ざりの読み]
---
# 顕示技術優位（RTA）

## 定義

顕示技術優位（RTA: Revealed Technological Advantage）は、ある国や企業が特定の技術分野にどれだけ偏って出願しているか（得意分野の「顕れ方」）を示す比率である。経済学の貿易統計で使う顕示比較優位の考え方を特許に移したもので、Soete と Wyatt が 1983 年に外国出願の統計を使って提示した [S1]。OECD は次の形で使っている [S2]。

RTA = （主体 i の分野 j の特許シェア）÷（主体 i の全分野の特許シェア）

言い換えると、「分野 j の世界全体の特許のうち i が占める割合」を「全分野の特許のうち i が占める割合」で割った値である。

## 何が分かるか

値の読み方は単純で、1 なら特化も不得意もなく世界の平均的な構成と同じ、1 を超えれば得意分野、1 未満なら手薄な分野、0 ならその分野の特許が無い、となる [S2]。件数の多い少ないではなく「構成の偏り」を見る指標であることが要点である。

たとえば件数が少ない小国でも、特定分野で RTA が 3 を超えていれば、その分野に絞って技術を蓄積していると読める。逆に、全分野で件数が多い大企業は、RTA が 1 付近に並ぶことが多い。

## 計算のしかた

必要なデータは、(1) 主体（国・出願人）、(2) 技術分野（国際特許分類（IPC）のサブクラスや、分野の対応表でまとめた分類）、(3) 件数（できれば同じ出願の重複を除いたファミリー単位）である。データは PATSTAT や PATENTSCOPE などの公的データで取れる。手順は次のとおり。

1. 主体 × 分野の件数表を作る
2. 各行（主体）の合計と各列（分野）の合計、全体の合計を出す
3. （主体 i の分野 j 件数 ÷ 分野 j の全体件数）÷（主体 i の総件数 ÷ 全体の総件数）を計算する

OECD は国際出願（PCT）、のちには 5 大特許庁（IP5）のファミリーを使って国ごとの RTA を公表している [S2]。

## 具体例

（架空の例）世界の特許が 10,000 件で、うち電池分野が 1,000 件（10%）。A 社の出願は 200 件で、うち電池が 60 件。A 社の電池分野のシェアは 60 ÷ 1,000 = 6%、全分野のシェアは 200 ÷ 10,000 = 2%。RTA = 6 ÷ 2 = 3 となり、A 社は電池に強く特化していると読める。

## 注意点

- 件数が少ない主体や分野では、1 件の違いで値が大きく動く。最低件数の足切りを置くか、複数年を合算する
- 値の範囲が 0 から無限大で、1 を境に左右非対称になる。平均や回帰に使うときは、対称にする変換が研究で使われる。たとえば Grupp の方式は（RTA² − 1）÷（RTA² + 1）× 100 に変える（未検証）
- 比率なので、全体の件数が少ない年や、分野の分類が粗いと偏りが出る。分類の粒度で結論が変わる
- 国の出願制度や出願先の選び方の違いが混ざる。外国出願だけで測る場合は特に、市場の大きさの影響を受ける（[country-filing-differences](country-filing-differences.md) を参照）
- 1983 年の原論文で、式の表記が上と完全に同じかは確かめていない（未検証）

## 関連

分野の集中を 1 つの数字で見る [hhi](hhi.md)、出願人別の件数を比べる [applicant-ranking](applicant-ranking.md)、複数の指標を並べる [portfolio-analysis](portfolio-analysis.md)。件数の限界は [count-is-not-value](count-is-not-value.md) を参照。
