---
id: mobile-service-bm-patents
title: ビジネス方法の特許によるモバイルサービスの機会探索
title_en: A patent-based approach for the identification of technology-based service opportunities
type: 分析レポート
stage: [分析, 解釈]
purpose: [事業開発, 経営戦略]
level: 応用
tags: [新規事業, 特許分類, 統計, 可視化, 韓国]
origin: Chulhyun Kim・Hakyeon Lee（2020、Computers & Industrial Engineering）
related: [technology-convergence, portfolio-analysis, use-discovery, growth-rate, whitespace-analysis, morphology-analysis]
sources:
  - title: Kim, C., Lee, H. (2020) A patent-based approach for the identification of technology-based service opportunities. Computers & Industrial Engineering, 144, 106464（DOI のページ）
    url: https://doi.org/10.1016/j.cie.2020.106464
    accessed: 2026-12-02
  - title: 同論文の書誌と要旨（ソウル科学技術大学の研究者データベース）
    url: https://pure.seoultech.ac.kr/en/publications/a-patent-based-approach-for-the-identification-of-technology-base/
    accessed: 2026-12-02
  - title: 同論文の書誌と著者の所属（OpenAlex）
    url: https://api.openalex.org/works/doi:10.1016/j.cie.2020.106464
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations: {}
---
# ビジネス方法の特許によるモバイルサービスの機会探索

## 基本情報

韓国の 2 人の研究者による学術論文で、2020 年に Computers & Industrial Engineering 誌の第 144 巻（論文番号 106464）に載った [S1][S2]。著者は Chulhyun Kim（仁徳大学）と Hakyeon Lee（ソウル科学技術大学）である [S3]。対象はモバイルサービスで、ビジネス方法の特許（ビジネスモデル特許）を材料にしている。英語の論文で、本文は出版社のサイトにある。ここでの記述は、本文が読めなかったため、要旨と書誌による。

## 問い

技術を土台にしたサービス（技術基盤サービス）を新しく作るとき、最初の「どの機会を狙うか」を、データに基づいて決められないか。著者らは、これまでのサービス機会の探索が顧客への聞き取りなど顧客中心の方法に偏り、データと定量的な手法が足りなかったと見ている [S2]。そこで、サービスのしくみを書いたビジネス方法の特許を読めば、どのサービスが重要で、どれが伸びているかを測れるのではないか、という問いを立てた。

## 母集団と手法

要旨によれば、手順は 4 段である [S2]。

1. ビジネス方法の特許に付いた分類の共起（1 件の特許に複数の分類が同時に付くこと）を数え、サービスどうしの相互の関係を表す行列を作る
2. 階層の間や要素の間の相互の影響を扱える意思決定の手法である分析的ネットワーク・プロセス（ANP: Analytic Network Process）で、技術基盤サービスの優先度を出す
3. 時期をずらしながら効率を比べる包絡分析法の窓分析（DEA window analysis: Data Envelopment Analysis window analysis）で、サービスごとの重要度と、その伸びの速さを計算する
4. 重要度と伸びの 2 つを使ったポートフォリオの地図を描き、機会を見つけて管理する

使った特許の国・分類の範囲・期間・件数は、要旨に書かれていない（未検証）。地図の 2 軸が「重要度」と「伸び」であることも、要旨の流れからの読み取りで、本文では確かめていない（未検証）。

## 主な結果

- モバイルサービスを事例にして、上の 4 段の手順が実際に回ることを示した [S2]。
- 著者らは、この手順が新しいサービスを作る初期の段階（曖昧な前段階、fuzzy front end）の不確かさを減らすのに役立つと述べている [S2]。
- どのモバイルサービスが有望と判定されたか、具体的な順位や数値は要旨に載っておらず、確認していない（未検証）。

## 手法として学べること

まねできる点は 3 つある。第 1 に、ビジネス方法の特許を「サービスの設計図」として扱う発想である。製品の技術ではなく、決済・配信・位置情報の使い方といったサービスのしくみの出願を集めると、サービス事業の動きを特許から追える（架空の例: 位置情報と決済の分類がよく一緒に付く特許が増えていれば、その組み合わせのサービスが育っていると読む）。第 2 に、分類の共起を「サービスどうしのつながり」と読み替え、つながりの多いサービスを重く見る点である。これは技術融合の分析と同じ材料の使い方で、ANP のような重み付けの手法につなげている。第 3 に、重要度と伸びの 2 軸で並べ、すぐ取り組む機会と見守る機会を分ける点で、ポートフォリオ分析の型にそのまま乗る。

限界もある。ビジネス方法の特許は国ごとに登録の基準が違い、とくに米国では 2014 年の最高裁判決のあと登録が難しくなった（未検証）。出願の数がサービスの実態をそのまま映すとは言えない（未検証）。また、ANP と DEA は重みや入出力の選び方で結果が変わるため、自分で使うときは、選んだ指標とその理由を記録し、別の設定でも順位が大きく変わらないかを確かめる必要がある。
