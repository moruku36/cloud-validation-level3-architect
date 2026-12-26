# Level 3 — Swarm repeated-grading calibration
**English** · [日本語](SWARM-GRADING-CALIBRATION.ja.md) · [Home](../../README.md)

Snapshot: 26 Dec 2026, [Swarm revision 2b9a213](https://github.com/moruku36/ai-swarm-orchestrator/tree/2b9a213af675c09d3141c4be7640bf6f77253a22), the source of the following measurements. This is a cross-repository evidence summary, not new design generation, regrading, or a live deployment.

## What was actually tested

Two frozen answers (A = historical Opus 5.5 design, B = historical Astra 6.3 design) to the same fictional service requirements. The Swarm experiment regraded each answer three times independently using Claude Opus 5.6 and Gemini 4 Carbon High. The first 12 accepted gradings were compared with 12 further accepted gradings using eight additional interpretation rules; answer, rubric and gate wording stayed unchanged. No earlier scores, author identity or other answer were knowingly included in the instructions, subject to the source experiment's limits. This tests **measurement variability**, not autonomous architect performance across business scenarios.

| Answer | Grader | Before rules (three totals) | With rules (three totals) |
| --- | --- | --- | --- |
| A | Opus 5.6 | 81, 83, 79 (81.0) | 78, 81, 78 (79.0) |
| A | Gemini Carbon High | 82, 83, 83 (82.7) | 76, 79, 81 (78.7) |
| B | Opus 5.6 | 80, 80, 75 (78.3) | 82, 82, 82 (82.0) |
| B | Gemini Carbon High | 85, 85, 83 (84.3) | 85, 85, 83 (84.3) |

Independent arithmetic read-back of the two source CSVs: all 24 weighted totals match the existing rubric. We also reproduced the authors' split definition (rating span ≥2 or crossing its minimum, or differing gate verdicts). A split is counted per answer × criterion (34 possible places across the two answers), not per independent task.

| Diagnostic | Original wording | Clarified wording |
| --- | ---: | ---: |
| Accepted gradings | 12 | 12 |
| Score ≥80 | 10/12 | 8/12 |
| Score >80 | 8/12 | 8/12 |
| All measured score/rating/gate conditions | 1/12 | 0/12 |
| Split places | 11 | 3 |
| Answer B mean gap (Gemini − Opus) | 6.0 | 2.33 |
| G2 PASS / HOLD / FAIL | 6 / 5 / 1 | 0 / 0 / 12 |
| G4 PASS / HOLD / FAIL | 9 / 3 / 0 | 0 / 12 / 0 |

Nine earlier split places resolved and one new split appeared (A Security/IAM); A G1 and B G3 remained split. Before clarification, the graders ranked the answers differently; afterwards both rank B higher. The original one apparently passing review did **not** assess unresolved critical problems (P0), so no full Level 3 pass was established. G2/G4 after clarification block even 85-point ratings. Agreement can increase while acceptance decreases. This is not evidence of greater correctness or improved answer quality.

Across these two rounds, 24 accepted gradings from 28 calls; the first round had three quota failures, the second one citation-format retry. Claude CLI estimated $2.81 and $3.64 respectively (around $6.45 total estimate, not a bill); Gemini cost unknown. Retain failed attempts and costs separately; do not count failed calls as accepted grades.

## Interim third-answer test: not yet scored

[Preregistered plan](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/second-answer/PLAN.md): C is the historical B-2 answer from revision `cbcc26d`, to the same underlying scenario, not a new independently authored business brief. Six of 18 gradings (three each without/with version 3 readings) by GPT-6.3 Astra High via Codex were accepted on first attempt, with 179,934 tokens reported, cost unknown. As of the pinned snapshot 12 Opus/Gemini gradings remain planned for Dec 27. No ratings have been inspected here, no conclusion or scoring trend is asserted. Preserve the prespecified Opus/Gemini verdict and treat Codex as a secondary reference only. Cross-answer validity does not establish cross-scenario generalization.

## Implications for the next design trial

1. Keep original scores and gates fixed as historical observations. Explicitly version interpretation rules, use blind independent graders with identical evidence and visibility manifests, retain disagreements and human-only adjudication. Have graders capture unresolved P0 separately; missing P0 assessment prevents a full acceptance claim.
2. Calibrate G1 traceability vs domestic location evidence, G2 unknown cost subtotal versus unspecified amounts, G3 design omissions vs external evidence (including fault-generated copies), G4 recovery coverage, and avoid double-penalizing the same gap. Do not tune scoring until a model 'passes'. The v3 rules remain provisional until the holdout test and human review; keep the raw v2 data.
3. Distinguish reviewer calibration from the [RSIBench-inspired harness comparison](HARNESS-COMPARISON-PLAN.en.md), which actually compares design generation workflows on new independent briefs. Do not count these 24 repeated grades as 24 independent design attempts. Separate within-answer variation, between-grader differences and new-scenario generalization.
4. The primary endpoint remains full safe design acceptance; score ≥80 and human review/rework time are separate outcomes. Live implementation verification belongs to [Level 2](https://github.com/moruku36/cloud-validation-level2-multicloud), not this desk study.

## Frozen sources

- [Round 1 results](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/RESULTS.md) · [raw ratings](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/ratings.csv)
- [Round 2 results](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/fixed-readings/RESULTS.md) · [raw ratings](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/fixed-readings/ratings.csv) · [v2 readings](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/fixed-readings/readings.md)
- [Third-answer plan only](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/second-answer/PLAN.md) · [v3 readings](https://github.com/moruku36/ai-swarm-orchestrator/blob/2b9a213af675c09d3141c4be7640bf6f77253a22/experiments/grading-calibration/second-answer/readings.md)

Data are reported by the Swarm project; only arithmetic and the diagnostic summaries were independently recomputed for this note. No new external inference, grading or cloud operations.
