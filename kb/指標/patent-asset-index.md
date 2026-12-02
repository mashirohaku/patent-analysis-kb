---
id: patent-asset-index
title: 'パテント・アセット・インデックス（Patent Asset Index）'
title_en: 'Patent Asset Index'
type: 指標
stage: [分析, 解釈]
purpose: [経営戦略, 投資・提携, 知財実務]
level: 実務
tags: [価値評価, 引用, 競合分析, 統計, 欧州]
origin: 'Ernst と Omland（2011、World Patent Information）。商用サービスが算出'
related: [forward-citations, family-size, portfolio-analysis, competitor-benchmarking, count-is-not-value, patent-portfolio-value-analysis, basf-patent-indicator-disclosure, patstat, curevac-portfolio-profile]
sources:
  - title: 'Ernst, H. & Omland, N. (2011) "The Patent Asset Index – A new approach to benchmark patent portfolios", World Patent Information 33(1), 34-41'
    url: https://doi.org/10.1016/j.wpi.2010.08.008
    accessed: 2026-12-02
  - title: 'LexisNexis "Benchmarking Innovation Using the Patent Asset Index Methodology"（公開の方法論資料、2024）'
    url: https://lexisnexisip.com/wp-content/uploads/2024/06/The-Patent-Asset-Index.pdf
    accessed: 2026-12-02
  - title: 'BASF Report 2025 "Innovation"'
    url: https://report.basf.com/2025/en/combined-managements-report/fundamentals-of-the-group/strategy/innovation.html
    accessed: 2026-12-02
  - title: 'World Bank, World Development Indicators "GNI, Atlas method (current US$)"（API の指標の説明）'
    url: https://api.worldbank.org/v2/indicator/NY.GNP.ATLS.CD?format=json
    accessed: 2026-12-02
verification: 一部未検証
status: 現行
next_review: 2027-03-02
updated: 2026-12-02
relations:
  requires: [forward-citations]
  complements: [family-size, portfolio-analysis]
  demonstrated_by: [basf-patent-indicator-disclosure, curevac-portfolio-profile]
method:
  questions: [自社と競合の特許ポートフォリオの強さは、件数ではなく質と市場の広さで見るとどう並ぶか, 1 つのファミリーが同じ分野の平均の何倍の重みを持つか]
  input:
    required: [ファミリーごとの被引用（世界の特許庁の引用）, ファミリーの国ごとの登録・係属の状態, 国ごとの国民総所得（GNI）, 技術分野と出願の年]
    optional: [出願人の名寄せと親子会社の対応]
  output: [ファミリーごとの技術の関連度（Technology Relevance）, ファミリーごとの市場の広さ（Market Coverage）, ファミリーごとの競争上の影響（Competitive Impact）, ポートフォリオの合計値（Patent Asset Index）]
  suitable_for: [同じ分野の企業どうしのポートフォリオの比べ方の一つ, 件数だけの比較を補う]
  unsuitable_for: [1 件ごとの権利範囲や有効性の判断, 金額での特許の価値の算定, 算出の細部を自分で再現すること]
  quality_checks: [比べる企業の名寄せと子会社の範囲が同じか, 新しいファミリーの被引用の少なさ（打ち切り）を割り引いて読む, 失効したファミリーが 0 になる扱いで値が動いていないか]
  human_judgment: [比べる企業と技術分野の切り方, 指標の値を経営の判断にどこまで使うか, 利用の条件の確認]
---
# パテント・アセット・インデックス（Patent Asset Index）

## 定義

特許ファミリーごとに「技術の関連度（Technology Relevance）」と「市場の広さ（Market Coverage）」を掛け合わせて「競争上の影響（Competitive Impact）」を出し、それをポートフォリオのすべてのファミリーで足し合わせた値。経営学の研究者 Ernst と、特許分析の会社に所属する Omland が 2011 年に World Patent Information で発表した [S1]。現在は商用の分析サービスが算出して提供している [S2]。

式にすると次のとおり [S2]。

- 競争上の影響（ファミリー i）= 技術の関連度 i × 市場の広さ i
- Patent Asset Index（ポートフォリオ）= Σ 競争上の影響 i

技術の関連度は、他のファミリーから世界中で受けた被引用の数をもとに、(1) 古い特許ほど引用されやすい、(2) 特許庁ごとに引用の決まりが違う、(3) 技術分野ごとに引用の習慣が違う、の 3 点を補正した値で、平均が 1.0 になるよう作られている [S2]。市場の広さは、ファミリーが登録または係属している国の市場の大きさを、各国の国民総所得（GNI）で代え、米国を基準に表したもので、米国で登録された特許 1 件が 1.0 にあたる [S2]。

## 何が分かるか

件数の比較では、価値の高いファミリーも低いファミリーも 1 件と数えられる。この指標は、後の特許によく引用され、しかも大きな市場で守られているファミリーに重みを置くので、「多く持つ」と「強く持つ」を分けて見られる [S2]。競争上の影響は同じ分野のほかのファミリーとの相対値で示され、3 なら分野の平均的なファミリーの 3 倍の重みと読む [S2]。

企業の開示でも使われており、BASF は 2025 年の報告書で、この指数により化学業界の上位の会社に入ったと書いている [S3]。

原論文が化学業界の企業を比べ、指数と企業の評価との関係を確かめたとするまとめがあるが、本文と要旨は出版社のページで読めず、OpenAlex と Crossref にも要旨が無いため、検証の中身は確かめていない（未検証）。

## 計算のしかた

要るのは、ファミリーの単位にまとめた引用データ、ファミリーの国ごとの権利の状態（登録・係属・失効）、技術分野と出願の年、国ごとの国民総所得である。引用とファミリーは欧州特許庁の統計用データベース（PATSTAT）などで、国民総所得は世界銀行の世界開発指標（WDI）で国ごとに取れる [S4]。どの年・どの種類の国民総所得を使うかは、方法論の資料には書かれていない [S2]。

手順の考え方:
1. 出願人を名寄せし、比べる企業のファミリーをそろえる
2. ファミリーごとに被引用を数え、年・特許庁・分野で補正して技術の関連度を出す
3. 権利が生きている国の国民総所得を足し、米国を 1 として市場の広さを出す
4. 掛け合わせて競争上の影響を出し、企業ごとに足す

## 具体例

（架空の例）同じ分野の A 社と B 社がそれぞれ 3 ファミリーを持つ。A 社は技術の関連度 2.0・市場の広さ 1.5 のファミリーが 1 つと、どちらも 0.5 のファミリーが 2 つで、合計は 3.0＋0.25＋0.25＝3.5。B 社は 3 つとも関連度 1.0・市場の広さ 1.0 で、合計 3.0。件数は同じでも、A 社は強いファミリー 1 つに支えられ、B 社は平均的なファミリーが並ぶ形だと分かる。

## 注意点と限界

**計算に使うデータを手に入れられるか。** 指標そのものは商用サービスの中で算出され、公開のデータベースには無い。補正の式や係数・分野の区切りは方法論の資料にも示されておらず [S2]、引用・ファミリー・国民総所得の公開データから考え方をまねることはできても、同じ値は再現できない。値を自分で検算できない点は、報告書に使うときに書き添える。

**使う条件。** 値を使うにはサービスの契約が要り、社外の資料・報告書に載せてよいか、どの粒度まで出してよいかは契約の条件による（未検証）。公開の報告書に引くときは、提供元と算出時点を明記する。

**指標の性格。** 被引用に基づくため、新しいファミリーほど値が低く出やすく、補正しても打ち切りの影響は残りうる。市場の広さは国の経済規模で重み付けするので、その国でその技術の市場が大きいかどうかは表さない。権利範囲の広さや有効性、事業での実施は入っていない。失効したファミリーは競争上の影響が 0 になる扱いがあるとされ（未検証）、権利の放棄で値が大きく動きうる。

## 関連

技術の関連度の土台は被引用数（forward-citations）、市場の広さはファミリーサイズ（family-size）を国の重みで広げたものと読める。企業どうしの比べ方は競合ベンチマーク（competitor-benchmarking）とポートフォリオ分析（portfolio-analysis）、管理者の評価と組み合わせる方法はポートフォリオの価値評価（patent-portfolio-value-analysis）。「件数は価値ではない」（count-is-not-value）が、この指標が作られた動機にあたる。
