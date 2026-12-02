---
id: text-based-novelty
title: テキストに基づく新規性と影響の指標（新しい語・語の組み合わせとその再利用）
title_en: Text-based Novelty and Impact Measures
type: 指標
stage: [分析, 解釈]
purpose: [研究開発, 経営戦略, 投資・提携, 政策]
level: 応用
tags: [テキスト分析, 価値評価, 統計, データ整備, 米国]
origin: Arts・Hou・Gomez（2021, Research Policy）。コードとデータを公開
related: [forward-citations, recombinant-novelty, cd-index, radicalness, text-mining, patent-text-similarity, breakthrough-prediction, patentsview]
sources:
  - title: Arts, Hou, Gomez, Natural language processing to identify the creation and impact of new technologies in patent text - Code, data, and new measures, Research Policy 50(2), 104144（2021）
    url: https://doi.org/10.1016/j.respol.2020.104144
    accessed: 2026-12-02
  - title: Zenodo, USPTO patent text のデータ（record 3515985）
    url: https://zenodo.org/records/3515985
    accessed: 2026-12-02
  - title: Arts, Documentation USPTO patent text（同データの説明書 PDF）
    url: https://zenodo.org/records/3515985/files/0_Data_Description_Zenodo.pdf
    accessed: 2026-12-02
verification: 確認済み
status: 現行
next_review: 2027-12-02
updated: 2026-12-02
relations:
  requires: [text-mining]
  alternative_to: [recombinant-novelty]
  complements: [forward-citations, cd-index, patent-text-similarity]
method:
  questions: [この特許は特許の世界に初めて現れた語や語の組み合わせを持ち込んだか, 持ち込んだ語はその後どれだけ使われたか]
  input:
    required: [特許の題名・要約・請求項のテキスト, 出願日, 比べる基準になる過去の特許の語彙]
    optional: [公開済みの語と指標のデータ（米国特許）]
  output: [特許ごとの新しい語・2 語の連なり・3 語の連なり・語の組の数, それぞれを後の再利用で重み付けした数, 前後 5 年の特許との平均のコサイン類似度]
  suitable_for: [技術の新しさを分類や引用に頼らずに測る, 新しい技術を持ち込んだ特許の候補を大きな母集団から絞る]
  unsuitable_for: [法律上の新規性の判断, 出願したばかりの特許の影響の評価, 表記の違う言語や国の特許との直接の比較]
  quality_checks: [新しい語が誤記や語の連結の誤りでないか抜き取りで確かめる, 基準の語彙の期間と網羅を確かめる, 再利用を数える期間が特許の年で揃っているか確かめる]
  human_judgment: [ストップワードと一般語の除外の範囲, 新しい語が技術の新しさを表すかの読み取り, どの指標を評価に使うか]
---
# テキストに基づく新規性と影響の指標（新しい語・語の組み合わせとその再利用）

## 定義

特許の本文に、それまでのどの特許にも無かった語や語の組み合わせが初めて現れたかで新しさを測り、その語がのちの特許でどれだけ使われたかで影響を測る指標である。Arts らは、米国の全登録特許の題名・要約・請求項を処理し、新規性と影響の新しい指標を提案した [S1]。分類や引用ではなく、文章そのものから測る点が特徴になる。

公開データでは、特許ごとに次の数が用意されている [S3]。

- new_word: 特許が初めて持ち込んだ語（語幹にそろえた語）の数。初出は出願日で判定する
- new_bigram・new_trigram: 初めて現れた 2 語・3 語の連なりの数
- new_word_comb: 初めて現れた語の組（順番と位置を問わない 2 語の組）の数
- それぞれの _reuse 版: 持ち込んだ語ごとに、のちにその語を使った特許の数 u を数え、(1 + u) を足し合わせたもの
- backward_cosine・forward_cosine: 出願の前 5 年・後 5 年の特許との平均のコサイン類似度

## 何が分かるか

新しい語の数が多い特許は、新しい技術を持ち込んだ候補になる。再利用で重み付けした数が大きければ、その新しさが後の発明に広がったことを示す。Arts らは 2 つの比べ方で指標を確かめた。1 つはノーベル賞や全米発明家殿堂などに関わる特許で、根本的に新しく影響が大きいはずの群。もう 1 つは米国では登録されたが欧州特許庁と日本特許庁の両方で拒絶された特許で、新しさが乏しいはずの群である。要旨によれば、分類や被引用に基づく従来の指標より良く見分けられた [S1]。

## 計算のしかた

Arts らは、1969 年 3 月〜2018 年 5 月に登録された米国の実用特許 6,252,916 件の題名・要約・請求項を、PatentsView・米国特許庁の請求項のデータ・PATSTAT から集めた。1976 年より前の特許は約 45% しか取れず、請求項も無いが、基準の語彙を作るために含めている [S3]。

前処理は、小文字化と語への分割のあと、数字だけの語・1 文字の語・一般的なストップワード・1 件の特許にしか出ない語を除き、さらに技術と関係の薄い頻出語 32,255 語を手で選んで除く。最後に語幹にそろえる。語彙は 1,362,971 語になった [S3]。1980 年より前に出願された特許を基準の辞書にし、1980 年〜2018 年 2 月に出願された特許で初出の語・連なり・組を数える [S3]。

コード・データ・指標は公開されている。データの利用条件は非営利に限る（CC BY-NC 1.0）[S2]。実務で使うときは利用条件を先に確かめる。

## 具体例

（架空の例）ある特許が、それまでどの特許にも無かった語を 2 つ持ち込み、のちに一方を 120 件、もう一方を 0 件の特許が使ったとする。new_word は 2、new_word_reuse は (1 + 120) + (1 + 0) = 122 になる。同じ年の特許の中で new_word_reuse が上位の特許を抜き出せば、新しい技術の語を最初に持ち込み、その語が分野に広がった特許の候補が得られる。

## 注意点

- 学術上の新しさの指標で、特許法上の新規性の判断ではない。
- 語の連結の誤りなど、前処理の失敗も「新しい語」に数えられる。Arts らも誤って連結された語を除外の対象にしている [S3]。結果は抜き取りで確かめる。
- 再利用はのちの特許を数えるため、最近の特許ほど値が小さく出る。年をそろえて比べる。将来の再利用を予測の材料に使うと、予測の時点で知り得ない情報が混ざる。
- 米国の英語の特許での設計である。日本語の特許に当てはめるときは、語の切り出し（形態素解析）と基準の語彙を自分で作り直す必要がある。

## 関連

引用で影響を測る forward-citations、引用で置き換えか強化かを測る cd-index、分類の初めての組み合わせで新しさを測る recombinant-novelty、引用先の分野の違いを見る radicalness と比べて使う。文書の近さは patent-text-similarity、語の処理の基本は text-mining を参照。
