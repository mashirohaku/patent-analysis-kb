---
id: wipo-patent-analytics-handbook
title: WIPO 特許分析ハンドブック（2022）
title_en: The WIPO Patent Analytics Handbook
type: 文献
stage: [母集団作成, 前処理, 分析]
purpose: [知財実務, 研究開発, 政策]
level: 応用
tags: [引用, 特許分類, テキスト分析, 機械学習, 統計, 国際]
origin: Paul Oldham（2022 年）、WIPO の特許分析のオンライン教材
related: [wipo-open-source-patent-analytics, main-path-analysis, citation-analysis, text-mining, family-aggregation, ipc, embedding-clustering, patentsview]
sources:
  - title: The WIPO Patent Analytics Handbook（オンライン版の表紙と目次）
    url: https://wipo-analytics.github.io/handbook/
    accessed: 2026-12-02
  - title: The WIPO Patent Analytics Handbook, Introduction
    url: https://wipo-analytics.github.io/handbook/introduction.html
    accessed: 2026-12-02
  - title: The WIPO Patent Analytics Handbook, Preface
    url: https://wipo-analytics.github.io/handbook/preface.html
    accessed: 2026-12-02
  - title: wipo-analytics/handbook（GitHub リポジトリ）
    url: https://github.com/wipo-analytics/handbook
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations: {}
---
# WIPO 特許分析ハンドブック（2022）

## 書誌

著者は Paul Oldham、2022 年に公開されたオンラインの手引書で、世界知的所有権機関（WIPO）の名を冠している [S1]。R の文書作成の仕組み（R Markdown と bookdown）で書かれ、例に使ったコードが一緒に公開されている [S1][S3]。原稿とコードは GitHub の wipo-analytics の組織のリポジトリにあり、リポジトリのライセンスはクリエイティブ・コモンズ表示 4.0（CC-BY-4.0）で、説明には「作業中」と書かれている [S4]。入門の位置づけの『WIPO オープンソース特許分析マニュアル』を土台にし、その次の段階の手法を扱う本として位置づけられている [S2][S3]。

## 何を示したか

特許データの分析を、件数を数える段階から機械学習の段階まで、再現できる手順で示した。章は、科学文献、地理情報の付与（ジオコーディング）、特許データの集計、特許分類、特許引用、テキストマイニング、機械学習の順に並ぶ [S1]。再現性を重んじ、例には標準化された公開データや公的なデータを使う方針をとる [S3]。

各章の中身は具体的である [S2]。集計の章では、出願番号の構造、優先権、ファミリー（同じ発明の各国の出願のまとまり）を説明し、特許協力条約（PCT）の国際出願の動向を回帰で予測する例を扱う。分類の章では国際特許分類（IPC）と共通特許分類（CPC）の使い方を、動物の遺伝資源を題材に示す。引用の章では、前方引用（後の特許から引かれること）と後方引用（先の文献を引くこと）を、ゲノム編集の CRISPR を題材に扱い、主経路分析にも触れる。テキストマイニングの章では語の処理や語の並び（n-gram）を、機械学習の章では単語のベクトル、文書の分類、固有表現の抽出を扱う。

想定読者は、特許データを扱い始めた研究者・実務者と、扱う規模を広げたい経験者の両方である [S1][S3]。商用・無料の両方のツールとデータベースに触れる [S2]。

## 特許情報分析での使い道

第一に、集計の章は「何を 1 件と数えるか」を決める根拠になる。たとえば同じ発明が日本・米国・欧州に出願されていると、出願単位では 3 件、ファミリー単位では 1 件になる。ファミリーへの集約（family-aggregation）を説明するときの参考になる。第二に、引用の章は、引用分析（citation-analysis）と主経路分析（main-path-analysis）を手を動かして学ぶ教材になる。題材が CRISPR のように争いの多い分野なので、引用の流れで技術の系譜をたどる練習に向く。第三に、テキストマイニングと機械学習の章は、テキストマイニング（text-mining）や文書の埋め込みとクラスタリング（embedding-clustering）を、コードで再現しながら学ぶ入口になる。データの取得先として、米国特許商標庁（USPTO）系の PatentsView（patentsview）などの公開データが使われている [S2]。

## 限界・その後

主な道具は R で、R を使わない分析者には読みにくい部分がある [S1]。リポジトリが「作業中」と書かれているとおり、章ごとの完成度には差があり、今後の更新で中身が変わりうる [S4]。生成 AI による分類・要約のような 2023 年以降の手法は、2022 年の時点の本には入っていない。最新の手法は、別の総説や論文と組み合わせて補う必要がある。
