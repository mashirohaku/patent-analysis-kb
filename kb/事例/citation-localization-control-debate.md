---
id: citation-localization-control-debate
title: '引用の地域への集中は、比べる対照の特許の選び方で結論が割れた（Thompson・Fox-Kean 2005）'
title_en: 'Localization of Patent Citations Depended on How Control Patents Were Chosen (Thompson and Fox-Kean 2005)'
type: 事例
stage: [分析, 解釈]
purpose: [政策, 研究開発]
level: 応用
tags: [失敗事例, 引用, 特許分類, 統計, 政策]
origin: 'Jaffe・Trajtenberg・Henderson（1993 年）、Thompson・Fox-Kean（2005 年、American Economic Review）'
related: [citation-analysis, knowledge-flow-analysis, forward-citations, ipc, hall-jaffe-trajtenberg-2001, confirmation-bias]
sources:
  - title: 'Murata, Nakajima, Okamoto, Tamura, Localized knowledge spillovers and patent citations: A distance-based approach（Tsukuba Economics Working Papers No. 2010-010、2011 年 1 月）'
    url: https://pepp.hass.tsukuba.ac.jp/RePEc/2010-010.pdf
    accessed: 2026-12-06
  - title: 'Thompson, Fox-Kean, Patent Citations and the Geography of Knowledge Spillovers: A Reassessment, American Economic Review 95(1), 450-460（2005 年 3 月、書誌）'
    url: https://ideas.repec.org/a/aea/aecrev/v95y2005i1p450-460.html
    accessed: 2026-12-06
  - title: 'Henderson, Jaffe, Trajtenberg, Patent Citations and the Geography of Knowledge Spillovers: A Reassessment: Comment, American Economic Review 95(1), 461-464（2005 年 3 月、書誌）'
    url: https://ideas.repec.org/a/aea/aecrev/v95y2005i1p461-464.html
    accessed: 2026-12-06
verification: 確認済み
status: 現行
next_review: 2027-12-06
updated: 2026-12-06
relations: {}
---
# 引用の地域への集中は、比べる対照の特許の選び方で結論が割れた（Thompson・Fox-Kean 2005）

## 概要

特許の引用が同じ地域に集中するという有名な結果は、比べる相手（対照の特許）を細かい技術分類で選び直すと、州と都市圏の水準では見えなくなった [S1][S2]。元の著者らが反論し、地域への集中の有無は決着しないとされた [S1][S3]。指標の作り方ひとつで結論が割れた例である。

## 背景

Jaffe・Trajtenberg・Henderson（1993）は、引用する特許と引用される特許の発明者が同じ州・都市圏にいる割合を、引用していない対照の特許と比べた [S1]。産業がもともと地域に集まっている分を対照で差し引き、それでも引用が近くに集中することを、知識の波及が地域に偏る証拠とした [S1]。

## 特許情報の使い方

対照の特許は、引用する特許と同じ技術分類から選ぶ。Jaffe らは 3 桁の分類を共有するものを選んだ [S1]。Thompson・Fox-Kean（2005）は、6 桁のより細かい小分類を共有するものを選び、さらに引用された特許と小分類が重なるものに絞った [S1][S2]。

誤りが起きうる工程は、指標の作りと解釈である。粗い分類で対照を選ぶと、同じ分類の中の技術の違いが残り、その技術が特定の地域に集まっているだけで「引用が近くに集中する」ように見えうる（推測）。防ぐには、対照の選び方（分類の階層）を変えて結果が残るかを確かめ、結論の強さを選び方とともに書く。

## 結果

細かい対照を使った Thompson・Fox-Kean は、州と都市圏の水準で地域への集中の証拠を見いださなかった [S1]。同じ号には元の著者らのコメントが載った [S3]。のちに Murata らは、州や都市圏の境界にとらわれない距離に基づく検定で、細かい対照を使っても集中を支える証拠があるとした [S1]。

（具体例の読み方）同じ「3 桁の分類」でも、中には地域の偏りが大きい細かい技術が混ざる。対照をその細かい技術に合わせると、引用の集中のうち技術の偏りによる分が差し引かれる。

## 学び

- 引用に基づく指標は、何と比べるか（対照の母集団）で結論が変わる。対照の選び方を報告に書く（citation-analysis、knowledge-flow-analysis）。
- 分類の階層（ipc）を粗くすると、技術の違いが他の要因の違いに見える。階層を変えた感度の確認を入れる。
- 自分の仮説に合う結果が出たときほど、別の対照で崩れないかを確かめる（confirmation-bias）。

## 注意

論争は決着していない。Thompson・Fox-Kean の結果は Murata らの論文の要約で確かめたもので、原論文の本文の数値と、国の水準の結果は本項では扱わない。Murata らは、知識の波及が州や都市圏の境界で止まると考える理由は無いとして境界をまたぐ波及も含めて検定しており、「地域への集中は無い」と断じる根拠にはならない [S1]。
