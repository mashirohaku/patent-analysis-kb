---
id: wipo-open-source-patent-analytics
title: WIPO オープンソース特許分析マニュアル
title_en: WIPO Manual on Open Source Patent Analytics
type: 文献
stage: [母集団作成, 前処理, 分析, 報告・活用]
purpose: [知財実務, 研究開発, 政策]
level: 実務
tags: [データ整備, 可視化, テキスト分析, 母集団]
origin: Paul Oldham（第 1 版 2016 年、第 2 版 2022 年）、WIPO、日本国特許庁の資金拠出
related: [patent-map, text-mining, patentscope, lens-org, applicant-name-normalization, noise-reduction]
sources:
  - title: WIPO Manual on Open Source Patent Analytics（第 2 版、オンライン版の序文）
    url: https://wipo-analytics.github.io/manual/preface.html
    accessed: 2026-11-29
  - title: WIPO Open Source Patent Analytics（USPTO 開発者ページによる紹介）
    url: https://developer.uspto.gov/node/93852
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# WIPO オープンソース特許分析マニュアル

## 書誌

世界知的所有権機関（WIPO）の特許ランドスケープ報告書シリーズの一冊として 2016 年に出た手引書が出発点で、題名は版によって揺れる（初版は「オープンソースのツールによる特許分析」の趣旨の題名で目録に載る）。著者は特許分析の実務家 Paul Oldham で、WIPO の担当者 Irene Kitsara が調整した。初版・第 2 版とも日本国特許庁の資金で作られた [S1]。第 2 版は 2022 年の版で、既存ツールの記述を更新し、新しいツールと動向の章を足している [S1]。オンライン版は GitHub 上で公開され、クリエイティブ・コモンズ表示（CC-BY）で使える [S1]。初版の刊行年や目録上の題名は検索結果の要約による（未検証）。

## 何を示したか

特許分析を、有料の商用ツールがなくても、無料・オープンソースのツールだけで一通り実行できることを、手順つきで示した。全体は「特許分析ワークフロー」に沿って組まれている。順に、スコーピング検索（おおまかに範囲を探る）、探索的な可視化、絞り込んだ検索、核となるデータセットの確定、データの整備、可視化と報告である [S1]。

扱うツールは段階ごとに分かれる。データの整備にはデータクレンジング用の OpenRefine、データマイニングには R や KNIME、ネットワークの描画には Gephi や VOSviewer、地図には QGIS、テキストマイニングには Python の NLTK や spaCy などが挙がる。データの取得先としては、The Lens、PATENTSCOPE、Espacenet、PatentsView、Google Patents などの無料データベースを解説する [S1]。章立ては、特許データのフィールドの理解、データの入手、整備、可視化、API（プログラムからデータを呼び出す窓口）の利用という順である [S1]。想定読者は初心者から上級のプログラマまでで、USPTO の開発者ページは、特許やプログラミングの予備知識を前提にしない実践的な入門として紹介している [S2]。

## 特許情報分析での使い道

第一に、出願人名の表記ゆれを直す作業は、OpenRefine のようなツールで再現できる。たとえば同じ会社が「Toyota Motor Corp」「トヨタ自動車」「TOYOTA JIDOSHA KK」と別々に載っている場合に、一覧を作って統合する（出願人の名寄せ: applicant-name-normalization）。第二に、ワークフローの前半は「広く探ってから絞る」考え方で、母集団のノイズ除去（noise-reduction）と同じ発想である。第三に、共起ネットワークや地図の描画は、テキストマイニング（text-mining）やパテントマップ（patent-map）を、費用をかけずに試す入口になる。データ源は PATENTSCOPE（patentscope）と The Lens（lens-org）の項目につながる。予算の限られた大学・中小企業・途上国の知財機関が、分析の内製化を始めるときの教材として使いやすい。

## 限界・その後

ツールの情報は刊行時点のもので、版が古いと画面や機能が変わっている。著者自身も、網羅的なツール紹介ではないと断っている [S1]。また、無料ツールの組み合わせは、設定やデータ整備の手間が商用ツールより大きく、分析者にある程度のスキルが要る。第 2 版は WIPO の特許分析ハンドブックとも結び付けられており [S1]、最新の手順は最新版のオンライン版で確かめるのがよい。
