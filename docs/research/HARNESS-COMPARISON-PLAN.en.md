# Level 3 research extension: final requirement re-check

**English** · [日本語](HARNESS-COMPARISON-PLAN.ja.md) · [Home](../../README.md)

**Status (2026-12-26): proposed, not executed.** [RSIBench v1](https://arxiv.org/html/2612.41450v1) reports that harness revisions can improve held-out outcomes with fixed model weights, but also reports a held-out regression in science despite training-side gains. This motivates a controlled comparison, not a claim about cloud design or a promise to cross 80 points.

## Hypothesis and design

Can a bounded final requirement re-check improve independent architectural acceptance, rather than merely the score? Compare a standard fresh Level 3 design (A) with the same design workflow plus a final re-read of the original requirements and a single bounded revision (B). The check asks the designer to map each requirement to the existing design/evidence, mark missing or contradictory evidence, and correct supported omissions. It must not fabricate measurements or treat missing owner decisions as resolved.

| Control | Specification |
| --- | --- |
| Common inputs | Identical scenario, provider choices, available evidence, model/version, reasoning setting, initial instructions, environment, maximum elapsed time and total token/spend ceiling. Record actual usage; no unapproved extra calls. |
| Treatment | Final requirement re-check using the original designer-visible requirements only. At most one revision inside the common ceiling. A receives the same resource ceiling but no mandated final checklist. |
| Selection vs evaluation | Use the already-public consumer-service scenario and prior failures (G3/G4, cost) to design the checklist and calibrate reviewers. Reserve distinct independently authored synthetic scenarios with new requirements/constraints before tuning; freeze scenario IDs, rubric, checklist, order and sample size before scoring. Never expose held-out grader-only facts or answers to designers. |
| Repetitions | Proposed pilot: at least 3 distinct held-out scenarios × 3 fresh paired repetitions per model (18 designs per model, subject to separately approved budget); randomized arm order, fresh sessions and no shared answer history. Report infeasible or interrupted pairs instead of replacing them selectively. |
| Evaluation | Freeze each answer; blind independent reviewers to arm, prior scores and model where possible. Apply the same scenario-specific rubric and verify disagreements without changing the gold standard. Keep reviewer variability separate from generation variability. |

## Measurements and adoption

- Primary: fraction of **all attempts** meeting the full existing Level 3 acceptance contract: ≥80/100, every category ≥3/5, all six mandatory categories ≥4/5, no unresolved P0, all six gates PASS. Report the ≥80 rate separately from full pass rate, plus every gate (especially deletion across copies and responsible recovery coverage).
- Report paired score differences, unresolved evidence/assumptions, hallucinated evidence, per-gate disagreements, actual elapsed time, tokens/spend (unknown values explicitly marked), and human review/rework minutes. Include incomplete attempts in denominators and show per-scenario outcomes and uncertainty; pilot results do not establish a frontier.
- Adopt the check only if a prespecified held-out comparison shows better full acceptance without safety-gate regression or unacceptable extra resources. If score increases without gate acceptance, report that as insufficient. Do not repeatedly tune on held-out failures; reserve a new untouched test set for changes.
- No live infrastructure changes, external data, paid run, additional permission, or production recommendation is authorized by this plan. No current result or rubric is revised.

See [previous methods and results](METHODS-RESULTS.en.md) and [RSIBench, §3–4](https://arxiv.org/html/2612.41450v1).
