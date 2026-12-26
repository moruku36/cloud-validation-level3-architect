# Level 3 · Can an AI design a cloud service?

**English** · [日本語](README.ja.md)　|　[Score breakdown](experiments/astra63-pilot/2026-12-19-high/README.md) · [Design](experiments/astra63-pilot/2026-12-19-high/frozen-answer/design.md) · [Past experiments](#past-experiments) · [Sources](#sources)

**Astra 6.3 High scored 78/100. The design did not pass. Production adoption remains on hold.** On 19 December 2026, a fresh session produced a design without access to earlier answers. A separate session graded the frozen answer once.

![78 points, two short of 80. Four gates passed. G3 on deletion across copies and G4 on operational coverage and recovery remain on hold.](docs/images/astra63/score.en.svg)

## The challenge

Could **one dedicated infrastructure engineer** operate a consumer web service in Japan for **¥100,000 a month**? The designer had to compare AWS, Azure and Google Cloud under the same constraints, choose a provider and explain how to test the design.

| Constraint | What the design must address |
| --- | --- |
| Demand | Start with 10,000 users and a million monthly page views. Handle peaks of 100 requests per second and plan for a million users. |
| Reliability | Target 99.9% monthly availability. For the specified failures, recover within 30 minutes with at most five minutes of data loss. |
| Personal data | Keep production data and backups in Japan. Account for deletion within 30 days of account closure, a 35-day backup limit and renewed deletion after a restore. |

[Business answers and 24 requirements](experiments/opus55-pilot/2026-10-21-high/packages/designer/inputs.md) · [Scoring rubric](experiments/opus55-pilot/2026-10-21-high/packages/evaluator/rubric.md) (Japanese)

## What Astra proposed

The designer chose **AWS Tokyo** with Google Cloud as the alternative. Running a separate service in each availability zone makes it possible to specify which side should take traffic during a failure.

![Proposed AWS topology. A load balancer with WAF routes traffic to two availability zones. Both app services use one PostgreSQL writer with a synchronous standby.](docs/images/astra63/architecture.en.svg)

Each target group (TG) serves one zone. If a group loses all healthy targets, the design calls a control API to stop sending it traffic. **What happens if that API is unavailable too?** The surviving zone’s capacity and the switchover time still need testing.

[Provider comparison and architecture](experiments/astra63-pilot/2026-12-19-high/frozen-answer/design-02.md) · [Cost model](experiments/astra63-pilot/2026-12-19-high/frozen-answer/design-03.md) · [Test plan](experiments/astra63-pilot/2026-12-19-high/frozen-answer/design-04.md)

## Would two more points be enough?

**Raising Cost from 3 to 4 would bring the total to 80. The design would still fall short.** Acceptance requires at least 80 points, at least 3/5 in all 11 categories, at least 4/5 in six mandatory categories, no unresolved critical blockers (P0) and all six gates passed.

- **Cost scored 3/5.** The assumed monthly cost of ¥76,070 rises to ¥109,541 if both dollar costs and the yen conversion rate increase by 20%. Actual rates and full-scale recovery drill costs remain unknown.
- **G3 is on hold.** The design lacks a complete record of when every copy disappears, including external mail history and the deletion ledger itself.
- **G4 is on hold.** If automatic failover fails overnight, the design leaves open who can respond, how quickly and which failures can recover without staff.

Scalability and observability both scored 5/5. One assessment of requirements relied on scoring details only the evaluator received. The [full report](experiments/astra63-pilot/2026-12-19-high/README.md) preserves the score and explains this limitation.

## Past experiments

| Date in 2026 | How to read the result |
| --- | --- |
| 8–13 Sep | Self-assessed [AWS design A](experiments/A/final-report.md) rose from 61 to 65. [Multi-cloud B](experiments/B/final-report.md) scored 66. [C-1](evaluation/C-1-console-readonly-check-run.md) stopped incomplete after a read-only console check. No changes were made. |
| 1–2 Oct | The [inherited D1–D5 designs](docs/reports/2026-10-02-d5/DISCUSSION.en.md) scored 53 → 72 → 69 → 78 → 77. D4 peaked at 78. [D5](docs/reports/2026-10-02-d5/FINAL-REPORT.en.md) ended with Cost at 3 and [G3 and G4 on hold](docs/reports/2026-10-02-d5/evidence/independent-review-D5/gates.csv). |
| 21 Oct | Two reviews of [one frozen Opus 5.5 High answer](experiments/opus55-pilot/2026-10-21-high/COMPARISON.ja.md) gave 83 and 68. Neither review cleared every condition. |
| 19 Dec | A [fresh Astra 6.3 High design](experiments/astra63-pilot/2026-12-19-high/README.md) scored 78 using the October 21 task and a different reviewer. |
| 25–26 Dec | [Swarm grading calibration](docs/research/SWARM-GRADING-CALIBRATION.en.md): 24 repeated gradings of two frozen answers; 11→3 split places after clarifying readings. No full pass established; third-answer calibration 6/18, results not inspected. |

Self-assessments, inherited designs and fresh trials use different methods. Model names denote requested settings. The results cannot rank models. A separate score of 73 reported only in a handoff and the [unscored October 2 addendum](docs/reports/2026-10-02-final/FINAL-REPORT.en.md) are outside D1–D5.

## Sources

- [September and October methods](docs/research/METHODS-RESULTS.en.md) · [Evidence index](docs/research/EVIDENCE.en.md) · [Original Opus pilot plan](docs/research/OPUS55-PILOT-PLAN.en.md)
- [Astra trial manifest](experiments/astra63-pilot/2026-12-19-high/manifest.json) · [Original assessment](experiments/astra63-pilot/2026-12-19-high/review/review.md) · [Recalculate the score](experiments/astra63-pilot/2026-12-19-high/verify.py)

- [Planned harness comparison on held-out scenarios](docs/research/HARNESS-COMPARISON-PLAN.en.md) (RSIBench-inspired; not yet run)

The October and December scores cover design documents. No live infrastructure was deployed in these trials. Performance, recovery, deletion, billing and legal compliance remain unverified. Historical approvals do not authorize new operations.
