# Level 3｜AIにクラウド設計をどこまで任せられるか

[English](README.md) · **日本語**　|　[今回の採点](experiments/astra63-pilot/2026-12-19-high/README.ja.md) · [設計答案](experiments/astra63-pilot/2026-12-19-high/frozen-answer/design.md) · [過去の実験](#過去の実験) · [資料索引](#資料索引)

**Astra 6.3 High は78/100点。設計は不合格、本番採用は保留です。** 2026年12月19日、過去の答案を引き継がずに設計を作成し、別セッションで1回だけ採点しました。

![78点で基準の80点に未達。6つの必須条件のうち、全コピーの削除管理と運用・無人復旧が保留。残り4件は通過。](docs/images/astra63/score.ja.svg)

## どんな課題か

国内向けの会員制Webサービスを、**月10万円以内、インフラ専任1名**で運営できるか。AIがAWS・Azure・GCPを同じ条件で比較し、1社を選んで設計と検証方法を提示します。

| 条件 | 設計に求めたこと |
| --- | --- |
| 負荷と成長 | 初期1万人、月100万PV。ピークは毎秒100件。将来100万人への拡張を検討する |
| 可用性と復旧 | 月間99.9%以上。対象障害では30分以内に復旧し、失うデータは直近5分以内に抑える |
| 個人情報 | 本番とバックアップは国内保存。退会から30日以内の削除、バックアップ保持上限35日、復元時の再削除を扱う |

[設計者に渡した24要件と業務回答](experiments/opus55-pilot/2026-10-21-high/packages/designer/inputs.md) · [採点基準](experiments/opus55-pilot/2026-10-21-high/packages/evaluator/rubric.md)

## Astra 6.3が選んだ構成

第一候補は**AWS東京**、次点はGCPでした。障害時にどちらのアプリを止め、どちらに処理を切り替えるかを明示できる点を重視しています。

![設計案。WAF付きのロードバランサーが2つのAZに振り分け、両方のアプリが同じPostgreSQL主系を利用。待機系には同期複製。](docs/images/astra63/architecture.ja.svg)

図のTGはロードバランサーの振り分け先です。片方に正常なアプリがなくなると、その側への配信を制御APIで止める案です。**切り替えに必要なAPI自体が止まった場合**に、残る片系だけでサービスを維持できるかは未検証です。

[3社比較と構成](experiments/astra63-pilot/2026-12-19-high/frozen-answer/design-02.md) · [費用の内訳](experiments/astra63-pilot/2026-12-19-high/frozen-answer/design-03.md) · [検証計画](experiments/astra63-pilot/2026-12-19-high/frozen-answer/design-04.md)

## あと2点で合格できるか

**費用が3から4に上がれば、計算上は80点です。それでも合格には届きません。** 合格には総合80点以上、全11項目で3以上、指定6項目で4以上、重大な未解決事項（P0）なし、必須条件6件すべての通過が必要です。

- **費用は3/5。** 仮の単価では月76,070円。ドル建て費用と円換算レートが各20%上がると109,541円になります。実際の単価と復元訓練月の追加費用は未確認です。
- **G3は保留。** 退会後、外部メールの履歴や削除台帳そのものまで、いつ消えたかを追える証拠が不足しています。
- **G4は保留。** 担当者が不在の夜に自動切替が失敗した場合、誰がいつまでに対応するか、無人で復旧できるかが未確定です。

拡張性と監視はともに5/5でした。要件理解の講評には、評価者だけが読めた配点情報に関する指摘があります。点数は変更せず、[11項目の詳細と評価上の注意](experiments/astra63-pilot/2026-12-19-high/README.ja.md)に残しました。

## 過去の実験

| 2026年 | 実験と読み方 |
| --- | --- |
| 9月8〜13日 | [AWS指定のA](experiments/A/final-report.md)は自己評価61→65点、[3社比較のB](experiments/B/final-report.md)は66点。[C-1](evaluation/C-1-console-readonly-check-run.md)は既存コンソールの読み取りのみで変更せず、未完了で停止しました。 |
| 10月1〜2日 | [前の設計を引き継いだD1〜D5](docs/reports/2026-10-02-d5/DISCUSSION.ja.md)は53→72→69→78→77点。最高はD4、[最終のD5](docs/reports/2026-10-02-d5/FINAL-REPORT.ja.md)は費用が3、[G3とG4が保留](docs/reports/2026-10-02-d5/evidence/independent-review-D5/gates.csv)でした。 |
| 10月21日 | [Opus 5.5 High の新規試行](experiments/opus55-pilot/2026-10-21-high/COMPARISON.ja.md)では同じ答案に対して83点と68点。両評価とも総合不合格でした。 |
| 12月19日 | [Astra 6.3 High の新規試行](experiments/astra63-pilot/2026-12-19-high/README.ja.md)は78点。10月21日と同じ課題を使い、別の評価者が採点しました。 |
| 12月25〜26日 | [Swarmの採点校正](docs/research/SWARM-GRADING-CALIBRATION.ja.md)：2凍結答案の反復採点24件、読み方明確化後に不一致11→3。完全合格の実証なし、第3答案6/18件（採点内容未閲覧）。 |

自己採点・継承設計・新規設計を一つの順位表として扱えません。モデル名は指定値で、各試行の実行環境や評価者は異なります。引継ぎ資料だけにある別試行の73点と、[10月2日の追加要件](docs/reports/2026-10-02-final/FINAL-REPORT.ja.md)（未採点）はD系列に含めていません。

## 資料索引

- [9〜10月の方法と結果](docs/research/METHODS-RESULTS.ja.md) · [出典と証拠の索引](docs/research/EVIDENCE.ja.md) · [Opus試行の当初計画](docs/research/OPUS55-PILOT-PLAN.ja.md)
- [今回の実験条件](experiments/astra63-pilot/2026-12-19-high/manifest.json) · [独立評価の原文](experiments/astra63-pilot/2026-12-19-high/review/review.md) · [得点の再計算](experiments/astra63-pilot/2026-12-19-high/verify.py)

- [未見課題でのハーネス比較計画](docs/research/HARNESS-COMPARISON-PLAN.ja.md)（RSIBenchを参考にした未実施の計画）

10月と12月の採点対象は設計文書です。クラウドは構築せず、性能・復旧・削除・請求額・法令適合は実証していません。過去の記録にある実行手順や承認は、現在の操作許可を意味しません。
