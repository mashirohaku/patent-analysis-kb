---
id: patent-family-search
title: パテントファミリー調査
title_en: Patent Family Search
type: 調査の種類
stage: [母集団作成, 前処理]
purpose: [知財実務, 経営戦略]
level: 入門
tags: [母集団, 国際出願, 権利情報]
origin: 欧州特許庁（EPO）のDOCDB・INPADOCのファミリー定義
related: [family-analysis, family-size, family-double-counting, global-dossier, legal-status-search, patstat]
sources:
  - title: EPO Patent families
    url: https://epo.org/en/searching-for-patents/helpful-resources/first-time-here/patent-families
    accessed: 2026-11-29
  - title: EPO DOCDB simple patent family
    url: https://epo.org/en/searching-for-patents/helpful-resources/first-time-here/patent-families/docdb
    accessed: 2026-11-29
  - title: EPO INPADOC extended patent family
    url: https://epo.org/en/searching-for-patents/helpful-resources/first-time-here/patent-families/inpadoc
    accessed: 2026-11-29
verification: 一部未検証
status: 現行
next_review: 2027-02-28
updated: 2026-11-29
---
# パテントファミリー調査

## 概要

同じ発明を各国・各地域に出願した特許文献の束（パテントファミリー）を、1 件の特許文献を起点にたどって洗い出す調査。外国の対応特許の有無、各国での権利の状態、同じ発明の重複の整理に使う。

## 使う場面

- 日本の公報しか手元にないとき、米国・欧州・中国に対応出願があるかを知りたい（侵害予防や権利状況の確認）。
- 母集団の件数を「発明の数」にそろえたい。同じ発明が国ごとに別の公報になっているため、そのままでは件数が膨らむ。
- 外国語の公報を、読める言語の対応公報に置き換えて読みたい。

## 進め方

1. 起点にする公報の番号（出願番号・公開番号・優先権番号のどれでもよい）を決める。
2. 定義を選ぶ。EPO は主に 2 種類を示している。簡易ファミリー（DOCDB simple family）は、メンバーの優先権が完全に同じものの集まりで、継続出願や分割出願は親と同じ束に入る。拡張ファミリー（INPADOC extended family）は、優先権で直接または間接につながるものの集まりで、簡易ファミリーより広い [S1][S2][S3]。
3. 無料のデータベース（Espacenet、J-PlatPat の対応出願表示、PATENTSCOPE など）でファミリーを表示し、メンバーの番号・国・公開日を表にする。
4. メンバーごとに権利状況（登録・拒絶・失効）を調べ、必要な国の公報を取得する。
5. 起点を変えて（別メンバーから）もう一度表示し、メンバーが増えないか確かめる。

## 具体例

（架空の例）日本の公開公報 1 件を起点に簡易ファミリーを表示すると、米国・欧州・中国の 3 件がつながった。拡張ファミリーでは、同じ出願人が後日出した改良出願が優先権でつながり、さらに 2 件増えた。侵害予防の目的なら拡張側まで見て、中国で登録されている改良出願の請求項を読む必要がある。件数集計の目的なら簡易ファミリー単位で数え、5 件ではなく 1 発明として扱う。

## 読み方と限界

- 同じ「ファミリー」でも、定義によってメンバーが違う。EPO の資料でも、四つの簡易ファミリーが 一つの拡張ファミリーにまとまる例が示されている（未検証）。結果を報告するときは、どの定義・どのデータベースで取ったかを書く。
- データベースごとにファミリーの作り方が違うため、同じ起点でもメンバーが一致しないことがある [S1]。
- 優先権を主張しない出願や、優先期間を過ぎた出願は、同じ発明でもファミリーにつながらない。技術内容が同じでも別の束になりうるので、番号だけでなく請求項も見る。
- ファミリーは「同じ発明を出した」ことを示すだけで、各国で権利が成立しているかは別に確かめる。

## 関連

ファミリー単位で件数や国別戦略を読む分析は family-analysis、国数や件数を指標にするのは family-size、数え方の誤りは family-double-counting を参照。外国の審査状況の確認には global-dossier と legal-status-search、全件を一括で扱う場合は patstat。
