---
id: panorama-2025
title: 'PANORAMA 2025 審査の判断の跡を残した特許データと評価基準'
title_en: 'PANORAMA: A Dataset and Benchmarks Capturing Decision Trails and Rationales in Patent Examination'
type: 文献
stage: [母集団作成, 分析, 解釈]
purpose: [知財実務, 研究開発]
level: 応用
tags: [生成AI, 機械学習, 審査, 権利情報]
origin: 'Lim ほか（2025、arXiv 2510.24774、NeurIPS 2025 採択）'
related: [prosecution-history-analysis, prior-art-search, llm-patent-analysis, llm-hallucination, uspto-open-data]
sources:
  - title: 'PANORAMA: A Dataset and Benchmarks Capturing Decision Trails and Rationales in Patent Examination（Lim ほか, arXiv 2510.24774, 2025）'
    url: https://arxiv.org/abs/2510.24774
    accessed: 2026-12-01
  - title: 'NeurIPS 2025 ポスター発表の頁（PANORAMA）'
    url: https://neurips.cc/virtual/2025/poster/121720
    accessed: 2026-12-01
  - title: 'Novel or Not? PatEx-Gym（Wang ほか, arXiv 2610.33503, 2026）'
    url: https://arxiv.org/abs/2610.33503
    accessed: 2026-12-01
verification: 確認済み
status: 現行
next_review: 2027-12-01
updated: 2026-12-01
relations: {}
---
# PANORAMA 2025 審査の判断の跡を残した特許データと評価基準

## 書誌

Hyunseung Lim ほか 10 名の論文で、2025 年 10 月に arXiv に投稿され（arXiv 2510.24774）[S1]、機械学習の国際会議 NeurIPS 2025 でポスター発表された [S2]。データは公開されている [S1]。

## 何を示したか

これまでの自然言語処理の研究は、特許審査を「登録されるかどうかを当てる」予測の問題として扱い、文章の類似度や過去の結果で学ばせた分類器で近似してきた。審査官が拒絶理由通知に書く判断の理由を一歩ずつ追う作りになっておらず、技術の現在地を測りにくい、というのが出発点である [S1]。

そこで、米国の審査記録 8,143 件について、出願時の書類・引用された全文献・最初の拒絶理由通知（Non-Final Rejection）・特許査定の通知までを、判断の跡として丸ごと残したデータを作った [S1]。さらに、その跡を審査の担当者がたどる順の工程（関係する先行技術を探す、引用文献の中で効いている段落を特定する、新規性と進歩性を判断する など）に分け、大規模言語モデル（LLM: Large Language Model）が各工程でどこまでできるかを別々に測れるようにした [S1]。

結果は、LLM は関係する先行技術を探すことと該当する段落を指し示すことは比較的よくできるが、請求項の新規性と進歩性（非自明性）の判断は苦手だった、というものである [S1]。

## 特許情報分析での使い道

- 生成 AI による特許の分析（llm-patent-analysis）を先行技術調査（prior-art-search）に使うとき、「候補を集めて該当段落を示す」までは任せ、「新規性・進歩性があるか」の結論は人が出す、という線引きの根拠になる
- 審査経過の分析（prosecution-history-analysis）で、拒絶理由通知の引用文献と効いた段落を工程ごとに整理する、というデータの組み方の参考になる。元の書類は米国の公的なデータ（uspto-open-data）から取れる
- 評価が工程ごとに分かれているので、自分の業務で AI に任せる工程を選ぶときの物差しになる

（架空の例）他社の登録特許の無効化の可能性を下調べするとき、LLM に請求項ごとの候補文献と該当段落を挙げさせ、人が段落を読んで構成要件との対応を確かめ、進歩性の判断は担当者が書く。

## 限界・その後

対象は米国の審査記録だけで、日本や欧州の審査の判断の型には当てはまらない可能性がある。候補の文献があらかじめ限られた集合から選ぶ形の評価のため、実務のように大量の文献から一から探す場面での力は測っていない。2026 年 10 月の PatEx-Gym（patex-gym-2026）は、既存の評価基準の多くが限られた固定の候補の集合に頼っていると指摘し、100 万件を超える特許の中を AI が自ら探す評価を出している [S3]。
