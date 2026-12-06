---
id: failure-genai-patent-search
title: 実務家の記事に見る失敗：生成 AI に存在しない公報や誤った分類を出された
title_en: "Failures in Practitioner Articles: Generative AI Returning Non-existent Patents and Wrong Classifications"
type: 事例
stage: [母集団作成, 解釈]
purpose: [知財実務, 研究開発]
level: 実務
tags: [失敗事例, 生成AI, 品質管理, 特許分類]
origin: 実務家の記事（ブログ・note・寄稿・フォーラム投稿、2023〜2026 年）
related: [llm-hallucination, llm-patent-analysis, agentic-prior-art-search, prior-art-search, keyword-design]
sources:
  - title: '「Can ChatGPT Be Used for Patent Search Work?」（IPWatchdog への寄稿、Jiaqi Liang、2023-03-20）'
    url: https://ipwatchdog.com/2023/03/20/can-chatgpt-used-patent-search-work/
    accessed: 2026-12-06
  - title: '「Fatal: The Gemini series (especially DeepResearch) hallucinates very severely in patent retrieval tasks」（Google AI Developers Forum の投稿、投稿者名 ding_fow、2025-07-09）'
    url: https://discuss.ai.google.dev/t/fatal-the-gemini-series-especially-deepresearch-hallucinates-very-severely-in-patent-retrieval-tasks/93108
    accessed: 2026-12-06
  - title: '「生成AI時代の特許調査のまとめ」（note、角渕由英、2026-01-04）'
    url: https://note.com/tsunobuchi/n/ne2e188e3b847
    accessed: 2026-12-06
verification: 一部未検証
status: 現行
next_review: 2027-03-06
updated: 2026-12-06
relations:
  limited_by: [llm-hallucination]
---
# 実務家の記事に見る失敗：生成 AI に存在しない公報や誤った分類を出された

## 概要

対話型の生成 AI に先行技術調査（prior-art-search）を手伝わせたところ、無関係な特許、誤った分類記号、見つからない公報が返ってきた、という失敗を実務家の記事から集めた項目である [S1][S2][S3]。生成 AI の誤り（llm-hallucination）が実務の中でどう現れるかの具体例として読める。ブログ・note の体験談と観察をまとめた項目で、第三者が確かめた事実ではない。

## 背景

中国の特許代理人である書き手は、外壁にらせん状のストローを巻いたカップを題材に、生成 AI での調査を 4 通り試した [S1]。個人の実務家（職種は書かれていない）は、ある特許に最も近い既存の特許を、調べものを代行する生成 AI の機能に探させた [S2]。弁理士の書き手は、生成 AI を特許調査に使うときの注意をまとめた [S3]。

## 特許情報の使い方

どこで誤ったか。[S1] では、関連する先行技術を直接聞くと題材と無関係な特許が返り、出させた分類記号は家庭用のコップではなく別の用途の飲用容器を指していた。抽出させた語を全部入れた検索式は狭すぎて 9 件しか出ず、多くが無関係だった [S1]。[S2] では、対象の特許を無効にできそうな比較文献として示された公報が、名称・出願人・要約で探しても見つからず、内容もリンクも作られたものだった。自分で確かめるよう求めても正しい番号は出ず、検索の裏付けを付けた別の設定でも番号と内容が誤っていた [S2]。[S3] は、AI が段落番号を添えて記載があると答えても、原文では別の内容が書かれていることがあると注意する。

書き手が挙げる原因は、言語モデルが特許データベースを引かずにもっともらしい番号や記号を作ること、そして誤りを自信のある口調で出すため気づきにくいことである。[S3] はこれを「AIは自信満々に間違える」と表す。

書き手が挙げる防ぎ方。[S1] は、技術内容を先に人が分析し、検索の要素は専門家が選び、AI は語の展開（keyword-design）と式の組み立てに使うこと、番号と記号は必ず確かめることを勧める。[S2] は示された書誌で自分で検索して実在を確かめた。[S3] は、引用を原文の PDF と照合する、記載が無ければ記載なしと書かせる、50 件ほどを人と AI の両方で判定して誤りの傾向を見る、迷う文献は除外せず残す、AI をどの工程で使い誰が確かめたかを報告書に書く、を挙げる。

## 結果

[S1] の書き手は、生成 AI だけでは調査を終えられず、得られる効率は限られると結論した。[S2] では、後の返信でも有効な結果が得られなかったと報告されている。

## 学び

- 生成 AI が出した公報番号・分類記号・段落番号は、データベースで実在と中身を確かめるまで使わない。
- 無効にできそうな文献のように、結論を大きく動かす出力ほど確かめを厚くする。
- 生成 AI に任せる工程（語の展開など）と、人が決める工程（検索の要素の選択）を分ける。

## 注意

[S1] は 2023 年 3 月時点の生成 AI での試しで、今のモデルや検索と連携した道具では結果が違う可能性が高い（未検証）。[S2] は匿名のフォーラム投稿で、書き手の職種も題材の特許も確かめられず、裏付けは弱い。[S3] は個別の試験結果ではなく注意点の整理である。日本語の個人記事で、存在しない公報番号が出たと具体的に書いたものは今回は見つけられていない。
