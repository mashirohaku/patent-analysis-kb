---
id: agentic-prior-art-search
title: 'AI エージェントによる先行技術の探索'
title_en: 'Agentic Prior-Art Search'
type: 検索技法
stage: [母集団作成, 解釈]
purpose: [知財実務, 研究開発, 事業開発]
level: 応用
tags: [生成AI, 機械学習, 母集団, 審査]
origin: '評価の枠組みは PANORAMA（Lim ほか 2025）、PatEx-Gym（Wang ほか 2026）、PatentAgentBench（Hu ほか 2026）'
related: [prior-art-search, semantic-search, search-strategy-documentation, recall-precision, non-patent-literature-search, llm-hallucination]
sources:
  - title: 'Novel or Not? PatEx-Gym: Agentic Prior-Art Search for Novelty Assessment in Patent Examination（Wang ほか, arXiv 2610.33503, 2026）'
    url: https://arxiv.org/abs/2610.33503
    accessed: 2026-12-01
  - title: 'PatentAgentBench: Benchmarking LLM Agents with Professional Patent Task Suites（Hu ほか, arXiv 2610.35031, 2026）'
    url: https://arxiv.org/abs/2610.35031
    accessed: 2026-12-01
  - title: 'PANORAMA: A Dataset and Benchmarks Capturing Decision Trails and Rationales in Patent Examination（Lim ほか, arXiv 2510.24774, 2025）'
    url: https://arxiv.org/abs/2510.24774
    accessed: 2026-12-01
  - title: 'Artificial Intelligence Search Automated Pilot Program - CLOSED（USPTO）'
    url: https://www.uspto.gov/patents/initiatives/automated-search-pilot-program
    accessed: 2026-12-01
verification: 確認済み
status: 現行
next_review: 2027-12-01
updated: 2026-12-01
relations:
  complements: [prior-art-search, search-strategy-documentation, recall-precision]
  limited_by: [llm-hallucination]
method:
  questions: [この発明の新規性を崩しうる文献はどこにあるか, 人の検索式で取りこぼした型の文献は無いか]
  input:
    required: [調べる発明の請求項または技術の説明, AI が検索できる特許と論文の文献の集まり]
    optional: [特許分類, 人が作った検索式とその結果]
  output: [候補の文献の順位付きの一覧, 検索語・開いた文献・根拠の段落を含む探索の記録, 判断の下書き]
  suitable_for: [先行技術調査の下調べ, 人の検索との突き合わせによる漏れの発見, 特許と論文をまたいだ探索]
  unsuitable_for: [新規性・進歩性の結論をそのまま採ること, 網羅性を保証すべき調査を AI だけで済ませること]
  quality_checks: [挙げた文献と段落が実在し原文と合うか, 人の検索結果との重なりと差, 探索の記録が残っているか, 実行日と模型の名前・版]
  human_judgment: [新規性・進歩性の判断, 調査の範囲と打ち切りの条件, 追加で探す分類や言い方の選択]
---
# AI エージェントによる先行技術の探索

## 概要

大規模言語モデル（LLM: Large Language Model）に検索の道具を持たせ、検索語を考える→結果を見る→文書を開いて読む→検索語を直す、を自分で繰り返させて先行技術を探す技法である [S1]。候補の文献をあらかじめ渡して選ばせる使い方と違い、大量の文献の集まりから一から探させる点が特徴で、2025〜2026 年にこの形の評価基準が相次いで出た [S1][S2]。

## 使う場面

- 先行技術調査（prior-art-search）の下調べで、人の検索式とは別の道筋から候補を集めたいとき
- 特許だけでなく論文も含めて探したいとき（PatEx-Gym の評価は 100 万件超の特許と 5 万 2,000 件の論文を対象にしている [S1]）
- 公的機関でも審査前の自動検索に使い始めている。米国特許商標庁（USPTO）の試行では、分類と明細書から最大 10 件の文献を関連の順に出した [S4]

## 進め方

1. 調べる発明を請求項の形で書き、AI が使える文献の集まりと検索の道具を決める。
2. AI に探させ、検索語・開いた文献・判断の根拠の段落を、探索の記録として全部残させる。最終の答えだけを見ない [S1]。
3. 同じ発明について、人も分類とキーワードで検索する。
4. AI と人の候補を突き合わせる。重ならない文献を両方とも読み、AI が拾った型（別の言い方・別の分類・論文）を人の検索式に足す。
5. 挙げられた文献と段落が実在し、原文と合うかを照合する。
6. 新規性・進歩性の判断は人が書く。

## 具体例

PANORAMA（2025）は、米国の審査記録 8,143 件で工程ごとに測り、LLM は関係する先行技術を探すことと該当段落を指し示すことは比較的できるが、新規性と進歩性の判断は苦手だと報告した [S3]。ただし候補が限られた評価である。候補を渡さずに探させる PatEx-Gym（2026）では、最先端の大きな模型でも先行技術を見つけること自体が難しいままで、最終の判断が当たったかだけでは審査の質を測りきれないとされた [S1]。PatentAgentBench（2026）も、新規性の調査・侵害予防調査・無効資料調査などの 8 業務で、今の AI は新規性の見極めやリスクの評価に苦労していると報告している [S2]。

（架空の例）蓄熱材の新規性の下調べで、AI エージェントの上位 20 件と人の検索の上位 20 件が 6 件しか重ならなかった。AI だけが挙げた 14 件のうち 3 件は別の分類にある関連文献で、その分類を人の検索式に足した。残りは関係が薄かった。

## 読み方と限界

- 評価基準の成績は、文献の集まり・言語・業務の切り方で大きく変わる。自分の調査の精度は、人の検索との突き合わせでしか分からない。
- AI は存在しない文献や段落を挙げることがある。番号と段落は必ずデータベースの原文で照合する。
- 網羅性を求められる調査（無効資料調査や侵害予防調査の結論）を AI だけで済ませる根拠は、現時点の公開の評価からは得られない。
- 模型の入れ替わりが速いので、実行日と模型の名前・版を記録し、検索の手順の記録（search-strategy-documentation）と同じく再現できる形で残す。

## 関連

文書の意味の近さで探す概念検索・セマンティック検索（semantic-search）は 1 回の照会で候補を出すのに対し、この技法は検索を繰り返して道筋を自分で直す。漏れと混入の測り方は再現率と適合率（recall-precision）、誤りの型は llm-hallucination を参照。
