---
id: keyword-bias
title: キーワードの偏りで母集団がゆがむ
title_en: Keyword Bias in Patent Search
type: 落とし穴
stage: [母集団作成, 解釈]
purpose: [知財実務, 研究開発, 経営戦略]
level: 実務
tags: [母集団, キーワード, 品質管理]
origin: 特許検索の実務で広く指摘される（検索サービス各社の解説）
related: [keyword-design, classification-keyword-combination, recall-precision, population-determines-conclusion, noise-reduction]
sources:
  - title: PatSeer, Common mistakes in patent search
    url: https://patseer.com/common-mistakes-in-patent-search/
    accessed: 2026-11-29
  - title: Wikipedia, Confirmation bias
    url: https://en.wikipedia.org/wiki/Confirmation_bias
    accessed: 2026-11-29
verification: 確認済み
status: 現行
next_review: 2027-11-30
updated: 2026-11-29
---
# キーワードの偏りで母集団がゆがむ

## 何が起きるか

検索式に入れた言葉だけで母集団をつくると、その言葉を使う文献ばかりが集まり、別の言葉で同じ技術を書いた文献が抜け落ちる。抜けた文献は件数にも出願人にも現れないので、動向や競合の姿が実際と違って見える。しかも、抜けたこと自体に気づきにくい。

## なぜ起きるか

特許の明細書は出願人ごとに用語が違う。同義語、略称、綴りの違い（英米の綴りの差など）、ハイフンや空白の有無で、同じ概念が別の文字列になる [S1]。検索式をつくる人は自分の使う言葉から考え始めるため、自分の仮説に合う語を選びやすい。この傾向は、仮説を支持する情報を探しがちだという確証バイアスの一種として説明できる [S2]。

## 具体例

カーボンナノチューブの特許を探すとき、「carbon nanotube」だけで検索すると、略称の CNT、SWCNT、MWCNT や bucky tube といった表記の文献は拾えない [S1]。検索式が自分の頭にある言葉だけで組まれていたため、略称で書く企業の出願が丸ごと抜け、その企業が小さく見える（誤った読み方）。同義語・略称・表記ゆれを洗い出して式に入れれば、その企業の出願も母集団に入る（正しい読み方）。

別の例（架空の例）: 「自動運転」と書く出願人が多い一方、ある企業は「自律走行」「運転支援」と書く。前者の語だけで検索すると、後者の企業の件数が過小になり、出願人ランキングの順位が入れ替わる。

## 防ぎ方

- 中心となる概念ごとに同義語・略称・綴りの変異・ハイフンと空白の揺れを一覧にし、上位概念と下位概念も加える [S1]
- 利用するデータベースが、ハイフンや空白をどう索引化しているかを確かめる [S1]
- 特許分類は言語や綴りに左右されないので、キーワードだけでは見落とす文献を拾う目的で併用する [S1]
- すでに関連と分かっている特許を数件選び、母集団に入っているかを確かめる（入っていなければ式の偏りを疑う）
- 検索結果を読んで見つかった新しい用語を式に戻し、繰り返して直す
- 仮説に合わない言葉・反対の立場の言葉も意識して試し、自分の仮説に引きずられた式になっていないかを点検する [S2]

## 関連

キーワードの設計（keyword-design）、分類とキーワードの掛け合わせ（classification-keyword-combination）、再現率と適合率（recall-precision）、母集団が結論を決める（population-determines-conclusion）、ノイズ除去と母集団の精査（noise-reduction）。
