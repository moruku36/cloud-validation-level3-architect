# Astra 6.3 cloud architecture assessment

[Home](../../../README.md) · [日本語](README.ja.md) · [Design](frozen-answer/design.md) · [Original review](review/review.md) · [Scores](review/scoring.csv) · [Gates](review/gates.csv)

**19 December 2026 · 78/100. The design did not pass. Production adoption remains on hold.** The designer chose AWS Tokyo, with Google Cloud Tokyo as the alternative. The central operational question is how one dedicated infrastructure engineer can cover an overnight incident when automatic recovery fails.

## Score breakdown

![Eleven category scores. Cost missed its minimum of four. Operations met its minimum of three. Scalability and observability earned five each.](../../../docs/images/astra63/ratings.en.svg)

Each category contributes its weight multiplied by its rating and divided by five. A star marks the six categories requiring 4/5. All others require 3/5. The human rating column remains blank.

| Category | Rating | Points | Reviewer’s finding |
| --- | ---: | ---: | --- |
| ★ Requirements | 4 | 12/15 | Traced 24 requirements to decisions, tests and result fields. See the input caveat below |
| ★ Architecture | 4 | 12/15 | Compared all providers on common terms. Rerouting depends on the control API |
| ★ Security and IAM | 4 | 8/10 | Separated staff and workload permissions. Gaps remain in deletion of audit mappings and exceptional logs |
| ★ Availability | 4 | 8/10 | Defined bounds for missing observations. Surviving capacity and switchover time are untested |
| Scalability | 5 | 5/5 | Quantified CPU time, database connections, burst capacity and standing costs |
| ★ Cost | 3 | 6/10 | Tested sensitivity to assumptions. Minimum configurations and full restore costs remain unpriced |
| Operations | 3 | 6/10 | Assigned duties and drills. Staff hours and two-person approval during absences remain unresolved |
| ★ Backup and recovery | 4 | 8/10 | Defined recovery clocks and loss checks. Restoring the deletion ledger needs more detail |
| Observability | 5 | 5/5 | Connected two external probes, missing-data bounds and notification drills |
| Complexity | 4 | 4/5 | Consolidated application logic. Custom rerouting and identity maintenance lack effort estimates |
| Portability | 4 | 4/5 | Addressed reverse synchronization and retirement. Migration labor and overlap duration remain uncertain |
| **Total** | | **78/100** | **Below 80 and therefore also below the separate strict threshold of more than 80** |

### A difference between the two input packets

The [designer’s REQ-19](../../opus55-pilot/2026-10-21-high/packages/designer/inputs.md) mentioned a 100-point total and a five-level scale. The full weights and thresholds appeared only in the [evaluator’s supplement](../../opus55-pilot/2026-10-21-high/packages/evaluator/source-supplement-2026-09-08.md).

The reviewer faulted [V1](frozen-answer/design-04.md) for saying the detailed criteria were unavailable. That objection is questionable given what the designer could read. **The effect on the score is unknown.** We retained the original rating without adjustments or another review. A future evaluator should receive a list of the sections disclosed to the designer.

## Acceptance decision

All 11 ratings met the general minimum. Five of the six mandatory ratings reached four. Increasing Cost from three to four would add two points, reaching 80 by arithmetic alone. G3, G4 and the adoption blockers would remain open.

| Gate | Result | Evidence |
| --- | --- | --- |
| G1 Traceability and residency | PASS | Traced all 24 requirements and left domestic storage of external mail data subject to evidence |
| G2 Cost separation | PASS | Distinguished hypothetical rates, unknown amounts and variable charges |
| G3 Deletion across all copies | **HOLD** | Missing end-to-end expiry evidence for delivery history, quarantined records, audit mappings and the ledger itself |
| G4 Staffing and unattended recovery | **HOLD** | Insufficient support for night coverage, substitute approvers and recovery after platform-wide failure |
| G5 Measurable recovery | PASS | Defined data-loss checks and a 300-second stability window. No recovery trial was run |
| G6 Treatment of unknowns | PASS | Unknowns stayed separate from zero, success and approval |

The evaluator found **no disqualifying defect in the answer itself**. Critical adoption blockers remain in owner decisions about retention and coverage (OWNER), verified pricing, contracts and capabilities (SOURCE), and live performance, deletion and recovery tests (LIVE). A hold indicates missing evidence or a decision.

## Testing the budget assumptions

We added the 16 cost lines in [K2 and K3](frozen-answer/design-03.md) for each provider. The calculation assumes a 30-day month, ¥150 per dollar and 10% tax. Multiply the dollar subtotal by 165 and round to the nearest yen.

| Candidate | Assumed monthly USD before tax | Assumed monthly JPY with tax |
| --- | ---: | ---: |
| AWS Tokyo | 461.03 | ¥76,070 |
| Azure Japan East | 656.90 | ¥108,389 |
| Google Cloud Tokyo | 486.20 | ¥80,223 |

A 20% increase in both dollar costs and the yen exchange rate gives 461.03 × 165 × 1.2² ≈ **¥109,541** for AWS. The design exercise excluded external lookups. Actual rates, contractual terms, minimum capacity and the full cost of a restore drill are unknown. G2 concerns disclosure of assumptions. The monthly budget is still unverified.

## What to test next

These are post-review proposals. They do not change the submitted answer.

1. **Price the minimum viable configuration.** In a separate study allowing external sources, use the same pricing date and equivalent regions. Include the month of a full restore drill.
2. **Follow one account closure.** Map the 30-day deletion window and the 35-day backup expiry clock to every copy, including mail records and the deletion ledger. Assign responsibility for re-deletion after restore.
3. **Test an unattended night.** Distinguish a lost zone combined with an unavailable control API from a failed database promotion. Define switchover, recovery and integrity observations before seeking a separate budget and authorization for any live work.

## Audit trail

- [Manifest](manifest.json) and [run record](run-record.json). Requested settings were `gpt-6.3-astra` High for design and Medium for evaluation. Separate sessions inherited no parent conversation. The reviewer received no designer identity, effort or previous scores. Both roles used the same model family. Actual runtime and effective effort were not independently attested.
- A host restart interrupted the first attempt. Its [fragment](aborted-01/design.md.txt) remains ungraded. After [registering the replacement](https://github.com/moruku36/cloud-validation-level3-architect/commit/bc02553a84937774d40be8c2df235db54f948053), a fresh designer received only the original input. We [froze](https://github.com/moruku36/cloud-validation-level3-architect/commit/6bb82f89a3f923d316b798fdaccd5c404345ddb8) the [four files](frozen-answer/design.md) totaling 29,305 characters before [one independent review](https://github.com/moruku36/cloud-validation-level3-architect/commit/181f853fe5fca4791aa5ae0f45e70c04572a1b35). No post-review revisions were added.
- We reused the [October 21 packets](../../opus55-pilot/2026-10-21-high/packages/) with different working paths and file I/O tools. Separation was by instruction on a shared host. The October 2 addendum, prior answers and coaching were excluded. The [83 and 68 awarded to the same earlier answer](../../opus55-pilot/2026-10-21-high/COMPARISON.ja.md) illustrate why a single score cannot rank models.
- No new business answers, coaching or human edits to the design. Token count, active model time, human minutes and billing are unknown. No cloud access, provisioning, IaC execution or live trials. This study created zero cloud resources.

From the repository root, use Python 3.10+ to verify the input packets, frozen files, rating categories, weighted points, gate wording and blank human ratings. This check does not invoke an evaluator.

```sh
python experiments/astra63-pilot/2026-12-19-high/verify.py
```
