---
id: ec-ma-innovation-markup
title: 欧州委員会 M&A がイノベーションと価格の上乗せに与える影響
title_en: "Study on the impact of mergers reviewed by the European Commission on innovation and markups (European Commission, 2026)"
type: 分析レポート
stage: [分析, 解釈, 報告・活用]
purpose: [政策, 投資・提携, 経営戦略]
level: 応用
tags: [M&A, 引用, 政策, 統計, データ整備, 欧州]
origin: 欧州委員会 競争総局（DG COMP）の委託研究、Joel Stiebale・Florian Szücs（2026 年）
related: [forward-citations, citation-analysis, patstat, applicant-name-normalization, ma-due-diligence, ec-dow-dupont-merger-review, count-is-not-value]
sources:
  - title: European Commission, Study on the impact of mergers reviewed by the European Commission on innovation and markups - An empirical investigation (EU Publications, 2026)
    url: https://op.europa.eu/en/publication-detail/-/publication/9c7e01aa-b889-11f1-81de-01aa75ed71a1/language-en
    accessed: 2026-12-02
  - title: European Commission, DG Competition, Impact of mergers on innovation and markups (4 September 2026)
    url: https://competition-policy.ec.europa.eu/about/reaching-out/impact-mergers-innovation-and-markups_en
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [forward-citations, patstat, applicant-name-normalization]
  limited_by: [count-is-not-value]
---
# 欧州委員会 M&A がイノベーションと価格の上乗せに与える影響

## 基本情報

欧州委員会の競争総局（DG COMP: Directorate-General for Competition）が公表した事後評価の研究で、著者はデュッセルドルフ大学の Joel Stiebale とウィーン経済大学の Florian Szücs である [S2]。競争総局のページでの公表は 2026 年 9 月 4 日、EU の刊行物のサイトへの掲載は同年 9 月 23 日で、英語で書かれている [S1][S2]。対象は、欧州委員会が 1990〜2024 年に審査し、条件付きを含めて承認した 3,000 件超の企業の合併・買収（M&A）である [S2]。全文は同じページから PDF で入手できる [S2]。

## 問い

欧州委員会が承認した合併は、当事者と競合のイノベーションを増やしたか減らしたか。価格の上乗せ（マークアップ: 費用に対して価格をどれだけ上乗せできているか）はどう変わったか。合併の後の変化は、効率が上がった結果か、市場の支配力が強まった結果か [S1][S2]。EU の合併の指針の見直しに使うことを意識した研究である [S2]。

## 母集団と手法

欧州委員会の合併案件のデータベースから、合併の当事者と、審査で競合とされた企業を取り出した。これを欧州特許庁の世界の特許統計のデータベース（PATSTAT）の特許と、企業の財務のデータベースの決算と企業単位でつないだ [S1]。イノベーションの物差しは、被引用数で重み付けした特許の件数である [S1][S2]。企業×年のパネルを作り、合併の時期がずれていることを考えたイベントスタディと差の差の分析で、合併しなかった似た企業（マッチングで選んだ対照群）と比べている [S1]。会社名をどうそろえて特許とつないだかの細部は全文に当たっていない（未検証）。

## 主な結果

- 合併から 5 年間の平均で、被引用数で重み付けした特許の件数は、当事者・競合とも約 18% 減った [S1]。
- 同じ期間に、マークアップは当事者で約 4%、競合で約 3% 上がった。会計上の利益も上がる傾向がある [S1][S2]。
- イノベーションの減少は大企業と買収された側に集中し、戦略的に重要とされる分野を含む多くの技術分野で見られた。集中度の最も高い市場に限らない [S1]。
- 著者は、競合でも発明が減ったことを技術の競争が弱まった印、マークアップの上昇を市場の支配力が強まった印と読み、効率の向上では説明しにくいとした [S1][S2]。

示唆として、EU の合併の審査が平均して厳しすぎたという見方は、この結果からは支持されにくい [S1]。発明の量と質を合併の評価に入れることが、指針の見直しの論点になる。

## 手法として学べること

まねできる点は、特許を「会社のイノベーションの成果」として財務の数字と同じ企業×年の表に並べ、出来事（ここでは合併）の前後を対照群と比べる設計である。たとえば自社が買収を検討するとき、同じ業界で過去に合併した会社の特許の被引用の推移を、合併しなかった似た会社と並べれば、統合の後に研究開発の力が落ちやすいかを確かめられる（このデータベースでの整理）。件数だけでなく被引用で重み付けしているのも、質の変化を拾う工夫である [S1]。

限界もある。被引用数で重み付けした件数は、イノベーションの一面しか測らない。特許を出さない分野や営業秘密で守る発明は映らない。合併の後に特許の出し方（どの会社の名前で出すか）が変わると、企業単位のつなぎ方しだいで件数が動く。数字は承認された合併の平均で、個々の案件の評価にそのまま使うことはできない。
