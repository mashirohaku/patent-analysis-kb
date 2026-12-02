---
id: recombinant-novelty
title: 組み合わせの新規性（技術分類の初めての組み合わせ）
title_en: Recombinant Technological Novelty
type: 指標
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 事業開発]
level: 応用
tags: [特許分類, 引用, 価値評価, 統計, 欧州]
origin: Verhoeven・Bakker・Veugelers（ルーヴェン・カトリック大学。作業論文 2013、Research Policy 2016）。分類の初めての組み合わせを数える考え方は Fleming（2007）にさかのぼる
related: [technology-convergence, radicalness, text-based-novelty, cd-index, forward-citations, ipc, classification-revision, whitespace-analysis]
sources:
  - title: Verhoeven, Bakker, Veugelers, Measuring technological novelty with patent-based indicators, Research Policy（2016）
    url: https://doi.org/10.1016/j.respol.2015.11.010
    accessed: 2026-12-02
  - title: Verhoeven, Bakker, Veugelers, Identifying ex ante characteristics of Radical Inventions through patent-based indicators, KU Leuven MSI_1319（2013, 作業論文）
    url: https://lirias.kuleuven.be/retrieve/55b14159-ae57-4b62-bdc6-c30c60a963f8
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [ipc]
  alternative_to: [text-based-novelty]
  complements: [technology-convergence, radicalness]
  limited_by: [classification-revision]
method:
  questions: [この特許はそれまで一緒に使われたことのない技術を組み合わせたか, この特許はそれまで誰も頼らなかった分野の知識に頼ったか]
  input:
    required: [特許ごとの IPC（4 桁・6 桁）, 出願日, 後方引用と引用先の IPC, 比べる基準になる過去の全出願の分類]
    optional: [前方引用と引用元の IPC, ファミリーの情報]
  output: [特許ごとの初めての分類の組の数と、1 つ以上あるかの 2 値, 3 つの次元（新しい知識の源・新しい機能・新しい影響）の 2 値と合成の判定]
  suitable_for: [大きな母集団から急進的な発明の候補を出願の時点の情報で絞る, 技術の組み合わせの新しさを分野や企業で比べる]
  unsuitable_for: [発明が成功したかの判断, 法律上の新規性の判断, 細かすぎる分類の階層での比較]
  quality_checks: [分類の階層を変えて結果が保たれるか確かめる, 基準になる過去の出願の期間が十分か確かめる, 分類の改訂で生まれた見かけの新しい組を除く]
  human_judgment: [分類の階層の選び方, 新しい組み合わせが技術として意味を持つかの読み取り, 候補を急進的とみなすかの判断]
---
# 組み合わせの新規性（技術分類の初めての組み合わせ）

## 定義

ある特許に、それまでのどの出願にも一緒に付いたことのない分類の組が付いているか、またはそれまで結びついたことのない分類どうしを引用で結んでいるかで、技術の新しさを測る指標である。発明は既存の部品や知識の新しい組み合わせから生まれる、という見方に立つ。Verhoeven らは、急進的な発明を 3 つの次元で捉え、それぞれを分類と引用で測る指標を示した [S2]。

- 新しい機能（New Functionality）: 特許に付いた IPC の 2 つずつの組のうち、その特許の出願日より前のどの出願にも同時に付いたことのない組の数。Fleming（2007）にならう [S2]
- 新しい知識の源（New Origins）: 特許の分類と、その特許が引用した特許の分類の組のうち、それまで一度も引用で結ばれたことのない組の数。分類 A の特許が分類 B の特許を引用し、それまで A の特許が B の特許を引用したことがなければ 1 を足す [S2]
- 新しい影響（New Impact）: 逆に、その特許を引用した後の特許との間に、初めての分類の組ができた数 [S2]

はじめの 2 つは出願の時点で分かる性質で、3 つ目は後からしか分からない [S2]。Research Policy に載った版の題名と書誌は確かめた [S1]。掲載版で定義が変わっているかは確かめていない（未検証）。

## 何が分かるか

作業論文では、1980〜1995 年に欧州特許庁・米国特許庁・WIPO に出された出願 2,297,499 件で確かめた。3 つの指標の相関は多くが 0.3 以下で、別々のことを測っている。被引用数が平均から標準偏差の 5 倍を超える特許を飛躍の発明とみなすと、IPC の 4 桁で数えた 3 つの指標はどれも、飛躍の発明になる確率と正の関係があった。6 桁で数えると関係は弱く、新しい知識の源はむしろ負になった。著者は 6 桁では細かすぎる可能性を挙げている [S2]。

一方で著者は、新しい源の知識や原理に頼る発明は危うく、多くが失敗すると見込まれるとも述べる [S2]。値が高いことは、成功の約束ではなく急進性の性質を持つという意味である。

## 計算のしかた

特許ごとに IPC（4 桁と 6 桁）と出願日、後方引用と引用先の IPC を集める。作業論文では 1970 年以降の出願を基準にし、注目する出願より前の全出願で現れた組と比べて、初めての組を数えた。被引用はファミリー単位で数えた [S2]。公的なデータでは、分類と引用を持つ PATSTAT などから作れる。

## 具体例

作業論文のデータでは、新しい機能の組を持つ出願は IPC 4 桁で 0.15%、6 桁で 2.5% だった。新しい知識の源は 4 桁で約 1%、6 桁で約 22% だった [S2]。4 桁で初めての組を持つ特許は 1,000 件に 1〜2 件ほどの珍しさで、候補を絞る網として使える。

（架空の例）電池の負極の特許に H01M と A23L（食品）が初めて同時に付けば、新しい機能の値が 1 になる。食品の加工の技術を電極の材料づくりに持ち込んだ発明の候補として読み、明細書で中身を確かめる。

## 注意点

- 分類の階層で結果が大きく変わる。細かい階層ほど初めての組が増え、飛躍との関係は弱まった [S2]。比べるときは階層を揃える。
- 基準になる過去の出願が短いと、昔からある組も「初めて」と数えられる。データの始まりに近い年の出願は値が高く出やすいと考えられる（未検証）。
- 分類の改訂で新しい記号が生まれると、中身が新しくなくても初めての組に見えることがある（未検証）。
- 学術上の新しさで、法律上の新規性の判断ではない。

## 関連

分類の共起で分野の融合を見る technology-convergence、引用先の分野の違いを見る radicalness、文章から新しさを測る text-based-novelty、引用から置き換えか強化かを測る cd-index と比べて使う。結果の検証には forward-citations、分類の基礎は ipc。空白の探索 whitespace-analysis で、初めての組を新しさの手がかりに使える。
