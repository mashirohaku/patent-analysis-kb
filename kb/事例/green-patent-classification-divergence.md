---
id: green-patent-classification-divergence
title: 'グリーン特許は分類表で数えると混入も漏れも多い（Santarlasci ほか、Barbieri ほか）'
title_en: 'Classification-Based Green Patent Counts Include Many False Positives and Misses'
type: 事例
stage: [母集団作成, 前処理, 解釈]
purpose: [政策, 研究開発, 経営戦略]
level: 実務
tags: [失敗事例, 母集団, 特許分類, 品質管理, 政策, 統計]
origin: 'Santarlasci・Rungi・Zinilli（2025 年、arXiv）、Barbieri・Hötte・Persoon（2025 年、arXiv）'
related: [classification-revision, population-determines-conclusion, recall-precision, classification-accuracy-check, patstat, ukipo-net-zero-ip]
sources:
  - title: 'Santarlasci, Rungi, Zinilli, Seeing Through Green: Text-Based Classification of Green Patents（arXiv:2507.02287、v3 2026-11-29）'
    url: https://arxiv.org/html/2507.02287v3
    accessed: 2026-12-06
  - title: 'Barbieri, Hötte, Persoon, The evolving boundary of green technology（arXiv:2503.21310、v2 2026-09-10）'
    url: https://arxiv.org/abs/2503.21310
    accessed: 2026-12-06
verification: 確認済み
status: 現行
next_review: 2027-12-06
updated: 2026-12-06
relations:
  limited_by: [classification-revision]
---
# グリーン特許は分類表で数えると混入も漏れも多い（Santarlasci ほか、Barbieri ほか）

## 概要

環境技術（グリーン）の特許を分類表で数える従来の方法を、人が本文を読んで判定した正解と比べると、グリーンとされた特許の 7 割がグリーンでなく、本来のグリーンの発明の 3 分の 2 を拾えていなかった [S1]。別の研究は、分類の付け直しやデータベースの版で、見えるグリーン特許の数と中身が変わることを示した [S2]。

## 背景

グリーンの技術の特許は、分類の一覧で定義されることが多い。Santarlasci らが比べたのは、経済協力開発機構（OECD）の ENV-TECH、欧州特許庁（EPO）の Y02/Y04S の付与、世界知的所有権機関（WIPO）と国連気候変動枠組条約による国際特許分類（IPC）のグリーン・インベントリの 3 つで、これらを合わせた集合を従来の方法とした [S1]。

## 特許情報の使い方

誤りが起きる工程は母集団作成と前処理である。分類の一覧は分類の範囲を丸ごとグリーンと見なすため、関係の薄い特許が混ざる。逆に、分類の外にあるグリーンの発明は落ちる。

Santarlasci らは 1,600 件の文書を抽出し、使える 1,353 件を 5 人の判定者が読んで正解を作った [S1]。この正解で測ると、従来の方法の適合率（拾った中の正解の割合）は 0.300、再現率（正解のうち拾えた割合）は 0.334 だった [S1]。

防ぎ方として、抜き取った件の本文を読んで適合率と再現率を測ってから件数を使う、使った分類表とデータベースの版を記録する、という手順が考えられる（推測）。

## 結果

従来の方法がグリーンとしたファミリーのうち、著者らの語の辞書でもグリーンと判定されたのは約 18.6% だった [S1]。これは辞書による判定の割合で、人の判定ではない。辞書自身の適合率も正解に対して 0.587 だった [S1]。人の判定に基づく数字は先の適合率 0.300 で、「7 割がグリーンでない」はこちらを指す [S1]。

Barbieri らは 1980〜2016 年の出願のファミリーについて、EPO の世界特許統計データベース（PATSTAT）の 2019 年版と 2023 年版を突き合わせ、分類の付け直しで約 9%、分類の対象の拡大で約 10%、見えるグリーン特許が増えたと報告した [S2]。研究でよく使われる絞り込みは、グリーン特許の 42〜93% を外していた [S2]。影響は新しい発明、伸びの速い分野、アジアの特許庁に関わる特許で強かった [S2]。

## 学び

- 分類表で作った母集団は、件数を使う前に本文の抜き取りで適合率と再現率を測る（classification-accuracy-check、recall-precision）。
- データベースの版と分類の改訂で件数と国の構成が動く。版を記録し、版を変えても結論が残るかを見る（classification-revision、patstat）。
- 国や地域のグリーンの技術の比較（ukipo-net-zero-ip など）を引くときは、定義に使った分類表を確かめる。

## 注意

2 本とも査読前の arXiv の論文である。適合率 0.300 は 3 つの分類表を合わせた集合のもので、1 つの分類表だけなら誤りはより少ないと著者らは述べている [S1]。判定の基準（何をグリーンとするか）は著者らの判定の手引きによるため、別の基準では数字が変わりうる。
