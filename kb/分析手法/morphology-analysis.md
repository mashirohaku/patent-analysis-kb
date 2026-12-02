---
id: morphology-analysis
title: 形態分析による技術機会の探索
title_en: Keyword-based Morphology Analysis for Technology Opportunity Discovery
type: 分析手法
stage: [分析, 解釈]
purpose: [研究開発, 事業開発]
level: 実務
tags: [新規事業, 研究開発, テキスト分析, キーワード, 韓国]
origin: Yoon・Park（2005、Technological Forecasting and Social Change）。製品との連結は Yoon・Park・Coh（2014）、発明思考との組み合わせは Feng ほか（2020）
related: [whitespace-analysis, text-mining, use-discovery, product-landscape-analysis, function-based-opportunity-discovery, gtm-technology-opportunity, keyword-bias, rd-theme-selection]
sources:
  - title: 'Yoon, B., Park, Y. A systematic approach for identifying technology opportunities: Keyword-based morphology analysis. Technological Forecasting and Social Change 72(2), 145-160 (2005)'
    url: https://doi.org/10.1016/j.techfore.2004.08.011
    accessed: 2026-12-02
  - title: 'Yoon, B., Park, I., Coh, B. Exploring technological opportunities by linking technology and products: Application of morphology analysis and text mining. Technological Forecasting and Social Change 86, 287-303 (2014)'
    url: https://doi.org/10.1016/j.techfore.2013.10.013
    accessed: 2026-12-02
  - title: 'Feng, L., Niu, Y., Liu, Z., Wang, J., Zhang, K. Discovering Technology Opportunity by Keyword-Based Patent Analysis: A Hybrid Approach of Morphology Analysis and USIT. Sustainability 12(1), 136 (2020)'
    url: https://doi.org/10.3390/su12010136
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [text-mining]
  alternative_to: [gtm-technology-opportunity]
  complements: [product-landscape-analysis]
  limited_by: [keyword-bias]
method:
  questions:
    - 対象技術の構成要素の組み合わせのうち、まだ特許が出ていない組み合わせはどれか
    - 既存の技術をどの製品に広げられるか
  input:
    required: [対象技術の特許の本文（要約・請求項）, 特許から取り出したキーワード]
    optional: [特許分類（F ターム など）, 製品の説明, 専門家の知見]
  output:
    - 次元（構成要素）と値（各要素のとり得る形）の形態表
    - 特許が占める組み合わせと空いている組み合わせの一覧
    - 技術の案、または既存・応用・異種に分けた製品の候補
  suitable_for:
    - 構成要素がはっきりした技術の改良案・組み合わせ案を網羅的に挙げる
    - 予測の力が限られる中小企業が、手持ちの技術の広げ先を探す
  unsuitable_for:
    - 空いている組み合わせが実現できるか・売れるかの判断
    - 構成要素に分けにくい技術（ソフトウェアの全体の仕組み など）
  quality_checks:
    - 次元と値が対象技術を漏れなく、重なりなく覆っているかを専門家に見てもらう
    - 「空き」が本当に未出願か、母集団の外（他の分類・他の言語）で出ていないかを確かめる
    - キーワードのまとめ方で次元が変わらないか、語の選び方を変えて比べる
  human_judgment:
    - 次元と値の決め方
    - 空いた組み合わせから実現の見込みのある案を選ぶこと
---
# 形態分析による技術機会の探索

## 概要

形態分析は、技術を「次元（構成要素）」と「値（各要素のとり得る形）」の表に分け、その組み合わせを全部並べて考える方法である。特許の本文から取り出したキーワードで表を作り、特許がすでに占めている組み合わせと、まだ空いている組み合わせを見分けて、空きを技術機会の候補にする。この形を特許に当てはめた代表が Yoon・Park の論文である [S1]。

## 使う場面

研究開発のテーマを選ぶとき、対象技術の改良案や組み合わせ案を網羅的に挙げたい場面で使う。Yoon らは、技術機会の探索には「新しい技術を先読みする」型と「既存の技術を別の製品に当てはめる」型があるとし、後者は予測の力が限られる中小企業に向くと述べている（要旨による）[S2]。手持ちの技術の用途探索にも使える。

## 進め方

1. 対象技術の特許を集める。Feng らは炭層メタン（CBM: Coalbed Methane）の採掘について、2009〜2018 年の 1,385 件から専門家が 100 件に絞った [S3]
2. 特許の本文からキーワードを取り出す。Yoon・Park はテキストマイニングで取り出した語を因子分析でまとめ、技術の辞書を作る（要旨の一部による）[S1]。Feng らは語の重み（TF-IDF: Term Frequency–Inverse Document Frequency）で語を選び、語の埋め込み（Word2Vec）で 168 語を 40 のまとまりにした [S3]
3. まとまりを、特許分類（F ターム）と専門家の意見で次元と値に整える。Feng らの表は「仕組み・空間・材料」の 3 次元である [S3]
4. 各特許がどの組み合わせに当たるかを表に落とし、空いている組み合わせを挙げる [S1]
5. 空きを技術の案に直す。Feng らは、統一的構造化発明思考（USIT: Unified Structured Inventive Thinking）の手法を 5 つの「発明の型」にまとめ直し、次元と値を横に広げてから、次元どうしの組み合わせ（概念の案）と値どうしの組み合わせ（具体の案）の 2 段で案を作った [S3]
6. 専門家が実現できそうな案を選ぶ [S3]

## 具体例

Yoon・Park・Coh は、発光ダイオード（LED: Light Emitting Diode）の放熱の技術と LED 照明を例に、形態分析とテキストマイニングで技術と製品を結び、候補を「既存の製品・応用の製品・異種の製品」の 3 つに分けた（要旨による）[S2]。手持ちの放熱の技術を、照明以外の発熱する製品に当てはめる候補を出す、という使い方になる。詳しい手順と件数は要旨に無く、確かめていない（未検証）。

## 読み方と限界

空いている組み合わせは「誰も出していない」ことを示すだけで、作れない・要らないから空いている場合も多い。Feng らも、案は理論上のもので価値を測る仕組みが無いこと、機会と戦略のつながりが明示されないこと、手順が複雑で専門家の手が要ることを限界に挙げている [S3]。表の次元はキーワードの選び方で変わるため、語の偏りがそのまま機会の偏りになる。空きを見つけたあとは、需要・実現性・他社の権利を別に確かめる。

## 関連

空白の領域を探す点でホワイトスペース分析と同じ問いに答えるが、形態分析は「構成要素の組み合わせ」という明示の表を使う点が違う。地図の上の空白を統計で見つける生成位相マッピングは、同じ問いへの別の答え方である。製品の情報と結ぶ点では、語の埋め込みで特許と製品をつなぐ製品ランドスケープ分析と補い合う。
