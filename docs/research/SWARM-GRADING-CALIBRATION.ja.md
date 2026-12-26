# Level 3｜Swarmによる採点反復・校正の実測
[English](SWARM-GRADING-CALIBRATION.en.md) · **日本語** · [トップ](../../README.ja.md)

2026-12-26時点：[Swarm固定版 2b9a213](https://github.com/moruku36/ai-swarm-orchestrator/tree/2b9a213af675c09d3141c4be7640bf6f77253a22) の公開記録を整理した。新たな答案生成・採点・クラウド構築は行っていない。

## 実施済みの比較

同じ架空Webサービス課題の凍結答案A（過去のOpus 5.5設計）、B（過去のAstra 6.3設計）をClaude Opus 5.6とGemini 4 Carbon Highが各3回ずつ独立採点した。初回12件と、読み方8項目を明確化した追加12件を比較。答案、配点表、ゲート基準文は固定。依頼文に作者、過去点、別答案の存在は明示していないが、原資料の制約は残る。これは**採点の変動と解釈の校正**で、異なる業務課題に対する設計性能比較ではない。

| 答案 | 採点役 | 明確化前（3件） | 明確化後（3件） |
| --- | --- | --- | --- |
| A | Opus 5.6 | 81, 83, 79（平均81.0） | 78, 81, 78（79.0） |
| A | Gemini Carbon High | 82, 83, 83（82.7） | 76, 79, 81（78.7） |
| B | Opus 5.6 | 80, 80, 75（78.3） | 82, 82, 82（82.0） |
| B | Gemini Carbon High | 85, 85, 83（84.3） | 85, 85, 83（84.3） |

両CSVから24件の加重得点を独立再計算し、全件一致。元の定義（評点差2以上または最低基準を跨ぐ、もしくはゲート判定不一致）で不一致箇所も再集計した。不一致は2答案×17項目=34箇所に対する数で、独立課題数ではない。

| 指標 | 明確化前 | 明確化後 |
| --- | ---: | ---: |
| 採用された採点 | 12 | 12 |
| 80点以上 | 10/12 | 8/12 |
| 80点超 | 8/12 | 8/12 |
| 測定済みの得点・項目・ゲート条件を全充足 | 1/12 | 0/12 |
| 不一致箇所 | 11 | 3 |
| 答案Bの採点役間平均差（Gemini−Opus） | 6.0点 | 2.33点 |
| G2 PASS / HOLD / FAIL | 6 / 5 / 1 | 0 / 0 / 12 |
| G4 PASS / HOLD / FAIL | 9 / 3 / 0 | 0 / 12 / 0 |

不一致11箇所のうち9解消、1新規（AのSecurity/IAM）、2残存（AのG1・BのG3）。明確化前は採点役でA/Bの順位が逆だったが、後は両方Bを上位とした。ただし以前の1件も未解決P0の判定を採点役へ求めていないため、**Level3の完全合格を確立したものではない**。明確化後は85点でもG2・G4で不合格。合意の増加は正解・設計品質の改善を意味しない。

2回の集計では28呼び出しのうち採用24件。初回はGemini枠切れ3件、追加は引用形式の再試行1件。Claude CLI推定費用2.81ドル＋3.64ドル＝約6.45ドル（請求額ではない）、Geminiは不明。失敗試行と使用量は別記する。

## 第3答案の検証：途中経過のみ

[事前計画](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/second-answer/PLAN.md)：Cは`cbcc26d`版の過去B-2答案で、同じ業務課題に対する未使用答案。独立に作った新規業務課題ではない。GPT-6.3 Astra High（Codex）が第3版の読み方有無で各3回、計6/18件を初回採用、計179,934トークン、費用不明。この固定時点で残るOpus/Gemini12件は12/27予定。ここでは採点内容を未閲覧のまま保ち、途中結果の優劣や値を記載しない。事前に定めたOpus/Gemini判定が主で、Codexは補助的な参照とする。別答案での再現性と別業務課題への汎化を区別する。

## 今後のLevel3に反映する事項

1. 過去点・ゲートは履歴として保存。読み方の版、開示範囲、独立盲検採点、各評価者の生データ・人間の裁定を分ける。未解決P0を必須別欄にし、欠測なら完全合格を主張しない。
2. G1追跡性と国内所在の根拠、G2不明費用の別小計、G3設計欠落と外部確認（障害時に個人情報が残る記録含む）、G4無人復旧範囲、同じ欠落の重複減点を校正する。点を上げるために採点基準を調整しない。第3版は未使用答案検証・人間評定まで暫定扱い。
3. [RSIBenchを参考にしたハーネス比較](HARNESS-COMPARISON-PLAN.ja.md)では、別業務課題で実際の答案生成を比較する。今回の24採点を24独立設計試行と数えない。答案内ばらつき・採点者差・別課題への汎化を分離。
4. 主指標は安全な設計の完全合格率。80点到達率・人間のレビュー/手戻り時間を別に記録。実装・運用の実証は[Level2](https://github.com/moruku36/cloud-validation-level2-multicloud)で扱う。

## 固定出典
- [初回結果](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/RESULTS.md) · [採点CSV](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/ratings.csv)
- [追加結果](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/fixed-readings/RESULTS.md) · [採点CSV](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/fixed-readings/ratings.csv) · [第2版の読み方](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/fixed-readings/readings.md)
- [第3答案の事前計画・進捗のみ](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/second-answer/PLAN.md) · [第3版の読み方](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/second-answer/readings.md)

Swarmの報告に基づく結果であり、本記録では算術と不一致集計だけを独立に確認。新たな推論・採点・クラウド操作なし。
