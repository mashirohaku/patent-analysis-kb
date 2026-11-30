---
id: proximity-operators
title: 近傍演算とトランケーション
title_en: Proximity Operators and Truncation
type: 検索技法
stage: [母集団作成]
purpose: [知財実務, 研究開発]
level: 実務
tags: [キーワード, 母集団, 品質管理]
origin: 全文検索システムに共通する機能（記号と書式はデータベースごとに異なる）
related: [keyword-design, classification-keyword-combination, noise-reduction, recall-precision]
sources:
  - title: Google Patents ヘルプ（About Google Patents、ワイルドカードと近傍演算子）
    url: https://support.google.com/faqs/answer/7049475?hl=en
    accessed: 2026-11-29
  - title: EPO Did you know... Espacenet has special field operators for keywords?
    url: https://www.epo.org/en/searching-for-patents/helpful-resources/patent-knowledge-news/did-you-know-espacenet-has-special
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
relations:
  requires: [keyword-design]
  precedes: [recall-precision]
method:
  questions: [語 A と語 B が近くにある関連の強い文献はどれか, 語の活用や綴りの違いをまとめて拾えるか]
  input:
    required: [キーワードの設計で集めた概念ごとの語]
    optional: [使うデータベースの演算子の書式, 再現率を確かめる既知の特許]
  output: [近傍演算とトランケーションを使った検索式, 距離と語幹の長さを調整したあとの件数]
  suitable_for: [一般的な語どうしの AND で無関係な特許が混ざる調査, 同じ文脈で使われてほしい語を組にする検索, 英語の単数・複数・派生形を漏らさず拾う検索]
  unsuitable_for: [近傍演算に対応していないデータベースでの検索, 書き換えずに別のデータベースへ式を移すこと, Google Patents で取得する文献の範囲を近傍演算で絞ること]
  quality_checks: [使うデータベースの書式を確かめる, 上位と無作為に抜いた結果の中身を読む, 距離を短くしすぎて既知の特許を落としていないか確かめる, 語幹が短すぎて無関係な語を拾っていないか確かめる]
  human_judgment: [語の距離の指定, 語の順序を問うかどうか, トランケーションの語幹の長さ]
---
# 近傍演算とトランケーション

## 概要

近傍演算は「語 A と語 B が近くにある文献」を探す演算で、AND よりも関連の強い文献に絞れる。トランケーション（語尾や語中の省略、ワイルドカード）は、語の活用や綴りの違いをまとめて拾う記号である。どちらも、キーワードの設計で集めた語を検索式にする段階で使う。

## 使う場面

- 一般的な語どうしの AND で、無関係な特許が大量に混ざるとき
- 「電池」と「冷却」のように、同じ文脈で使われてほしい語を組にしたいとき
- 英語の単数・複数・派生形（battery / batteries、cool / cooling / cooled）を漏らさず拾いたいとき

## 進め方

1. 使うデータベースの書式を確認する。記号と数字の書き方は共通ではない。
2. 距離の指定を決める。語の順序を問う演算（A の直後に B）と、順序を問わない演算（A と B が n 語以内）がある。同じ文の中に収まる語は、おおむね数語から十数語以内が目安だが、目的と文書の書き方で調整する。
3. 語尾の変化はトランケーションで書く。語幹が短すぎると無関係な語まで拾う（例: 「cat*」は category も拾う）。
4. 概念ごとに括弧でまとめてから近傍演算でつなぐ。例（書式は架空）: （電池 OR battery*）が（冷却 OR cool*）の 10 語以内にある。
5. 件数と、上位・無作為抽出した結果の中身を確認し、距離や語幹の長さを調整する。

## 具体例

Google Patents では、ワイルドカードとして `?`（0 または 1 文字）、`*` や `$`（0 文字以上）、`#`（ちょうど 1 文字）が使える。近傍は `NEAR/x`（順不同で x 語以内）、`ADJ/x`（順序つき）などで、`WITH` は 20 語、`SAME` は 200 語を表す。例として `(safety ADJ/5 belt) NEAR/10 (baby OR child)` が示されている [S1]。なお同ヘルプによれば、この検索サービスでは近傍演算子は結果の順位づけに効くもので、取得される文献の範囲を決めるものではない [S1]。

Espacenet にも、キーワードの欄で使える近傍の演算子とワイルドカードがある。EPO はこれを「special field operators」として紹介している [S2]。ただし記号の細部と、スマート検索・詳細検索のどちらで使えるかは、公式ページで直接は確かめられていない（未検証）。

## 読み方と限界

- 近傍演算は文献の中の語の位置情報を使うため、対応していないデータベースでは使えない。同じ式を別のデータベースに移すときは書き換えが要る。
- 距離を短くしすぎると、請求項の長い修飾句のせいで本当に関連する特許を落とす。再現率を下げていないか、既知の特許で確かめる。
- 翻訳・機械翻訳された文書では語順が変わる。日本語は語の区切りが無いため、分かち書きの方式で近傍の数え方が変わりうる（未検証）。

## 関連

- 語を集める前段は keyword-design
- 分類と掛け合わせて絞る方法は classification-keyword-combination
- 絞りすぎ・拾いすぎの判断は recall-precision、混入の除去は noise-reduction
