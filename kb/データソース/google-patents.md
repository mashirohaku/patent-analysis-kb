---
id: google-patents
title: Google Patents
title_en: Google Patents
type: データソース
stage: [母集団作成, 分析]
purpose: [研究開発, 事業開発, 知財実務]
level: 入門
tags: [母集団, キーワード, 機械学習, 統計]
origin: Google（検索サービス。公開データセットは 2017 年に発表）
related: [prior-art-search, non-patent-literature-search, semantic-search, patentsview, cpc]
sources:
  - title: Google Patents のカバレッジ（Google ヘルプ）
    url: https://support.google.com/faqs/answer/7049585
    accessed: 2026-11-29
  - title: Google Patents Public Datasets（Google Cloud Blog, 2017）
    url: https://cloud.google.com/blog/topics/public-datasets/google-patents-public-datasets-connecting-public-paid-and-private-patent-data
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# Google Patents

## 概要

Google Patents は、Google が提供する無料の特許検索サービスである。公式ヘルプによれば、100 以上の特許庁から 1 億 2,000 万件以上の文献を収録し、うち全文が索引化されているのは米国・欧州・日本・中国・韓国・WIPO など 22 の庁である [S1]。収録件数は時とともに増えるため、数字はヘルプの記載時点のものである。

非英語の特許は機械翻訳された英語版が索引化され、英語のキーワードだけで検索できる [S1]。また、Google Scholar と Google Books の技術文献や書籍の複製、製品マニュアルなども含まれ、特許と論文を同じ画面で探せる [S1]。

## できること

- 英語のキーワードで、日本・中国・韓国などの特許を横断して検索する [S1]
- 共通特許分類（CPC: Cooperative Patent Classification）を使った分類の絞り込み。非特許文献にも CPC の機械分類が付く [S1]
- 検索結果の画面での、出願人・日付・国などの絞り込み（未検証）

大量分析には、2017 年に発表された Google Patents Public Datasets がある。これは、特許の書誌情報と米国特許の全文、機械翻訳した英語のタイトル・要約、審査経過、医薬品の特許リストなどを、BigQuery（SQL で分析する Google のクラウド上のデータ基盤）で結合して使える形にしたもので、書誌データは IFI CLAIMS と Google が提供する [S2]。画面では答えにくい「特許の何割が複数の発明者を持つか」のような集計を、SQL で出せる [S2]。

## 使いどころ

最初の当たりを付けるための先行技術調査（prior-art-search）や、非特許文献を併せた調査に向く。たとえば、英語の語句で「ヘアドライヤー」の周辺技術を当たり、論文と特許を同じ結果の中で眺めるといった使い方ができる。

分析の場面では、BigQuery の公開データセットを使うと、国別の公開件数や分類別の出願ピークを、自分でデータを集めなくても出せる [S2]。ただし、BigQuery は利用量に応じた課金になりうる（未検証）。データセットの内容は 2017 年の発表以降に変わっている可能性があるため、利用前に現在の公式ドキュメントで確認する [S2]。

## 使い方の例

画面では、英語のキーワードと CPC の記号を組み合わせて検索し、結果を日付や出願人で絞る。分析では、BigQuery の公開データセットに対して SQL で、国別・年別の件数を集計する、という流れになる [S2]。

## 注意点

- 網羅性は保証されていない。欠けがあればフィードバックを送るよう案内されている [S1]。
- 全文が使える範囲は庁ごとに異なる。全文が索引化される開始年より前の文献は、要約のみのものが多い [S1]。
- 機械翻訳に依存するため、技術用語の訳によって検索の取りこぼしが出うる。正式な調査では、各国の公式データベースの原文で確かめる（未検証）。
- 法的状態（権利が生きているか）は、画面の表示だけに頼らず公式のデータベースで確認する（未検証）。
