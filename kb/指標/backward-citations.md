---
id: backward-citations
title: '引用数・後方引用'
title_en: 'Backward Citations'
type: 指標
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 知財実務]
level: 実務
tags: [引用, 特許分類, 統計]
origin: 'NBER の引用データ研究（Hall・Jaffe・Trajtenberg、2001）などで整備'
related: [forward-citations, generality-originality, citation-analysis, citation-search, hall-jaffe-trajtenberg-2001, oecd-patent-quality-indicators]
sources:
  - title: 'NBER Working Paper 8498 "The NBER Patent Citations Data File: Lessons, Insights and Methodological Tools"'
    url: https://www.nber.org/papers/w8498
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  precedes: [generality-originality]
  validated_by: [hall-jaffe-trajtenberg-2001, oecd-patent-quality-indicators]
method:
  questions: [この特許は何の上に立っているか, 先行技術が厚く積み上がった分野か, 科学研究と近い分野か]
  input:
    required: [各特許の引用文献リスト]
    optional: [引用を付けたのが出願人か審査官か, 引用先の出願年と技術分野]
  output: [特許 1 件あたりの後方引用数, 特許文献と非特許文献に分けた引用数, 同じ国・年・分野の平均との比べ]
  suitable_for: [技術の背景にある知識の幅と量をつかむ, 論文や共同研究先を調べる手がかり]
  unsuitable_for: [技術的な影響を受けた系譜の断定, 国や年をまたいだそのままの比較]
  quality_checks: [引用の取得元と付けた人を明記する, 同じ国・同じ年・同じ分野の中で比べる, 年をまたぐときは年での補正を入れる]
  human_judgment: [審査官の引用を技術の系譜と読んでよいか, 比べる国・年・分野の範囲]
---
# 引用数・後方引用

## 定義

ある特許が、自分より前の特許や論文などをいくつ引用しているか。被引用数（前方引用）とは向きが逆で、「この特許は何の上に立っているか」を表す。式は、対象特許 i の後方引用数 = i の引用文献リストに載る件数。特許文献の引用と、論文など非特許文献の引用を分けて数えることが多い。

## 何が分かるか

後方引用は、その技術の背景にある知識の幅と量を映す。特許文献への引用が多ければ、積み上がった先行技術の多い分野であることを示す。論文などの非特許文献への引用が多ければ、科学研究と近い分野であることを示す（バイオ・医薬など。傾向としての説明で、数値は未検証）。

NBER の報告は、後方引用のデータから、引用の時間差（引用した特許と引用された特許の年の差）や、技術分野の広がりを表す指標を作っている [S1]。引用先の分野がばらつくほど、その特許は多様な知識を取り込んでいるとみなせる。これが独創性指数（generality-originality 参照）の考え方の元になる。

## 計算のしかた

必要なのは各特許の引用文献リスト。USPTO 由来のデータでは PatentsView、日本では特許庁が公開する審査の引用文献情報、欧州では Espacenet の引用情報などから取れる。国や機関によって誰が引用を付けるか（出願人か審査官か）が違うため、取得元を明記する。

## 具体例

（架空の例）ある特許 C の引用リストに、特許文献 12 件と論文 6 件が載っているとする。同じ分野の平均が特許文献 8 件・論文 1 件なら、C は先行技術が厚く、論文にも近い技術だと推測できる。この場合、大学との共同研究先や論文を調べる次の一手につながる。

## 注意点

引用数は、出願人や審査官の書き方の習慣に強く左右される。米国のように出願人が先行技術を開示する国では、引用が膨らむ傾向がある（未検証）。同じ国・同じ年・同じ分野の中で比べる。

審査官が付けた引用は、特許性を否定するための関連文献であることが多く、技術の系譜そのものではない。「引用されている＝技術的な影響を受けた」とは限らない。また、時代とともに特許の総数が増え、1 件あたりの引用数も増えているため、年をまたぐ比較には年での補正が要る [S1]。

## 関連

向きが逆の指標は被引用数（forward-citations）。後方引用から作る独創性指数は generality-originality。引用をたどる検索は citation-search、手法としては citation-analysis。
