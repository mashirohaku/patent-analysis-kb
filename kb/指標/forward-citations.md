---
id: forward-citations
title: '被引用数'
title_en: 'Forward Citations'
type: 指標
stage: [分析, 解釈]
purpose: [経営戦略, 投資・提携, 知財実務]
level: 実務
tags: [引用, 価値評価, 統計]
origin: 'Trajtenberg（1990）らの研究で広まる'
related: [backward-citations, citation-analysis, count-is-not-value, hall-jaffe-trajtenberg-2001, family-size, trajtenberg-1990, harhoff-1999, oecd-patent-quality-indicators]
sources:
  - title: 'NBER Working Paper 8498 "The NBER Patent Citations Data File: Lessons, Insights and Methodological Tools"'
    url: https://www.nber.org/papers/w8498
    accessed: 2026-11-29
  - title: 'NBER Working Paper 5741 "How to Count Patents and Value Intellectual Property"'
    url: https://nber.org/papers/w5741
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  complements: [family-size]
  limited_by: [count-is-not-value]
  validated_by: [hall-jaffe-trajtenberg-2001, trajtenberg-1990, harhoff-1999, oecd-patent-quality-indicators]
method:
  questions: [後続の技術開発の土台になった特許はどれか, 件数では見えない質の差はどこにあるか, 同じ時期の中で目立つ特許はどれか]
  input:
    required: [特許ごとの引用関係（引用元と引用先の番号）, 出願日・公開日]
    optional: [技術分野, 引用した側の出願人（自己引用の判定用）]
  output: [特許 1 件あたりの被引用数, 同じ公開年・分野の平均を 1 とした値, 他社からの被引用だけの数]
  suitable_for: [技術的な影響力の目安, 個々の特許の注目度の比較]
  unsuitable_for: [特許の価値そのものの断定, 公開年の違う特許の生の数での比較]
  quality_checks: [発行からの年数と技術分野をそろえる, 打ち切りの補正（年・分野の平均で割るなど）を入れる, 国をまたぐときは同じ基準で数え直す]
  human_judgment: [自己引用を除くかどうか, 被引用の多さを価値とどこまで結びつけるか]
---
# 被引用数

## 定義

ある特許が、のちに出願・公開された別の特許から先行技術として引用された回数。「前方引用」とも呼ぶ。式にすると、対象特許 i の被引用数 = i を引用している後続特許の数（自己引用を除くかどうかは分析ごとに決める）。

## 何が分かるか

被引用数が多い特許は、後続の技術開発の土台になった可能性が高く、技術的な影響力の目安として使われる。個々の特許の「注目度」を見たいとき、件数だけでは分からない質の差を拾える。

被引用数と特許の経済的な価値が関係するという研究が積み重なっており、被引用数で重み付けした件数を技術の成果指標にする流れが、1990 年前後の Trajtenberg の研究から広がった（未検証）。ただし「引用された＝価値が高い」と言い切れるわけではなく、あくまで価値の代理指標である。

## 計算のしかた

必要なデータは、特許ごとの引用文献リスト（引用元と引用先の番号の対応）と、出願日・公開日。引用関係は米国特許商標庁（USPTO）のデータを整えた PatentsView や、NBER が公開した特許引用データファイルで取れる [S1]。日本の特許は審査官が付けた引用文献の情報を特許庁のデータから取る。

手順の例:
1. 母集団の特許番号を決める
2. 引用データで、各特許を引用した後続特許を数える
3. 発行からの年数と技術分野をそろえて比べる

## 具体例

（架空の例）電池材料の母集団 500 件で、2015 年公開の特許 A が 40 件、2022 年公開の特許 B が 8 件引用されていたとする。生の数字では A が上だが、B は引用される期間が短い。同じ公開年・同じ分野の平均を 1 としたとき A が 1.1、B が 2.5 なら、B のほうが同期の中で目立っていると読める。

## 注意点

最大の注意点は打ち切りである。新しい特許ほど引用される時間が短く、生の被引用数は年を越えて比べにくい。NBER の報告は、この問題への対処として、同じ年・同じ分野の平均で割る方法（固定効果）と、引用が起きる要因を計量モデルで分ける方法の二つを示している [S1]。

また、引用の習慣は国や分野で違う。米国の特許は出願人が引用文献を開示する義務があるため引用が多く、審査官だけが引用を付ける国とは数の性格が違う（未検証）。国をまたぐ比較では同じ基準で数え直す。

出願人自身が過去の自社特許を引用する自己引用は、技術の広がりではなく自社内の積み上げを表す。他社からの被引用だけを数える設計もある。また被引用数は特許の価値そのものではなく、価値と関連する指標にとどまる [S2]。

## 関連

引用の向きが逆の指標は後方引用（backward-citations）。引用を使った手法は引用分析（citation-analysis）。ファミリーサイズ（family-size）と組み合わせると価値の見立てが安定する。
