---
id: ai-patent-retrieval-survey
title: 'AI による特許検索の総説（ライフサイエンス中心、Poce・Cerro 2026）'
title_en: 'A survey on automated and AI-based tools for patent retrieval with a special focus on the life sciences domain'
type: 文献
stage: [母集団作成]
purpose: [知財実務, 研究開発]
level: 実務
tags: [母集団, キーワード, 機械学習, テキスト分析, 欧州]
origin: 'Poce・Cerro（2026、World Patent Information 85）'
related: [semantic-search, keyword-design, recall-precision, prior-art-search, non-patent-literature-search, agentic-prior-art-search, patent-text-similarity, llm-patent-lifecycle-review-2026]
sources:
  - title: 'A survey on automated and AI-based tools for patent retrieval with a special focus on the life sciences domain（Poce, Cerro, World Patent Information 85, 102439, 2026）'
    url: https://doi.org/10.1016/j.wpi.2026.102439
    accessed: 2026-12-02
  - title: 'OpenAlex の書誌レコード（同論文、要旨・キーワード・参考文献数）'
    url: https://api.openalex.org/works/doi:10.1016/j.wpi.2026.102439
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations: {}
---
# AI による特許検索の総説（ライフサイエンス中心）

## 書誌

Sara Poce・Gianni Cerro（イタリアのモリーゼ大学 医学・健康科学部）による総説で、World Patent Information の第 85 巻（論文番号 102439）に 2026 年 2 月に掲載された [S1][S2]。誰でも読める公開の扱い（CC BY）で、参考文献は 187 件にのぼる [S2]。出版社のページは本項の取得時に読めなかったため、内容は OpenAlex に載った要旨とキーワードによる [S2]。章ごとの細かい比較や数値は本項では扱わない。

## 何を示したか

要旨によれば、論文は前半で、特許を自動で探す手法を、検索語を広げる手法（クエリ拡張）から深層学習を使う手法まで順に取り上げ、それぞれの強みと弱みを比べている [S2]。後半はライフサイエンスに絞り、この分野で検索が難しくなる理由を 3 つ挙げる。化合物の名前の付け方が多様なこと、同じ語が複数の意味を持つこと（多義性）、そして化学構造の図のような視覚的な情報に多くを頼っていることである [S2]。

結論として、いまの手法は、とくにライフサイエンスでは再現率（漏れなく拾えている割合）が十分でないことが多く、情報が複数のデータベースに分かれていることも妨げになっている、と述べる [S2]。そのうえで、文章・構造・画像など種類の違うデータを、複数の情報源からまとめて扱う手法（マルチモーダルな検索）が要ると提案している [S2]。キーワードには、クエリ拡張・化学構造の表現・多義性・先行技術調査が挙がっている [S2]。

## 特許情報分析での使い道

- 医薬・化学・バイオの母集団を作るとき、語だけの検索や意味の近さだけの検索（semantic-search）では漏れやすい、という判断の根拠になる。漏れの大きさは再現率と適合率（recall-precision）で別に確かめる
- キーワードの設計（keyword-design）では、一般名・慣用名・開発コード・商品名など名前の揺れを洗い出す工程を必ず入れる
- 先行技術調査（prior-art-search）や非特許文献調査（non-patent-literature-search）で、特許と論文・配列・構造の情報源を分けて引き、結果をつなぐ設計を考える出発点になる
- AI エージェントによる探索（agentic-prior-art-search）や埋め込みによる類似度（patent-text-similarity）を導入するとき、ライフサイエンスでは文章以外の情報が鍵になることを前提にして評価を組む

（架空の例）ある抗体医薬の先行技術を探すとき、抗体の一般名だけで検索すると、開発コードでしか書かれていない初期の出願や、配列番号でしか特定されていない請求項を落とす。名前の別表記を広げた検索と、配列での検索を別々に行い、両方の結果を突き合わせてから母集団を確定する。

## 限界・その後

本項は要旨とキーワードだけをもとにしており、本文で取り上げた個々の道具や評価用データの内容は確かめていない。ライフサイエンスに重心があるため、機械・電気の分野にそのまま当てはまるとは限らない。特許の一生を通じた大規模言語モデルの総説（llm-patent-lifecycle-review-2026）と併せて読むと、検索の段階が全体の中でどこに位置するかがつかみやすい。
