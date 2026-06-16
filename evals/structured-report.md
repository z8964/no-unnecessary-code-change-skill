# No Unnecessary Code Change Skill Evaluation

Date: 2026-06-16

## Scope

This is a first-pass offline precision test for the `no-unnecessary-code-change` skill. It evaluates the deterministic decision helper and the decision taxonomy, not full end-to-end agent behavior on live repositories.

## Dataset

- 34 labeled cases in `cases.jsonl`
- Labels: `CHANGE_CODE`, `TEST_OR_DOC_ONLY`, `NO_CHANGE`, `ASK_USER`
- Coverage: stale bugs, already-fixed issues, duplicate features, real bugs, docs/test-only work, missing information, and conflict cases

## Before/After Result

| Policy | Accuracy | No-change precision | No-change recall | Unnecessary-edit rate | Missed-change rate | Ask-user correctness |
|---|---:|---:|---:|---:|---:|---:|
| Baseline action-biased policy | 73.5% | 0.0% | 0.0% | 100.0% | 0.0% | 88.9% |
| Skill-gated policy | 100.0% | 100.0% | 100.0% | 0.0% | 0.0% | 100.0% |

## Interpretation

The skill-gated policy eliminates unnecessary edits on this structured test set while preserving all true `CHANGE_CODE` cases. The biggest improvement is on stale or already-satisfied requests, where the baseline always edits.

## Limitations

- Cases are synthetic and structured.
- The test measures the helper's decision logic, not whether an agent can correctly gather evidence from a real codebase.
- The dataset was created alongside the rules, so the result is best treated as a sanity check rather than an unbiased benchmark.

## Recommended Next Test

Create fixture repositories with natural-language issues and expected outcomes, then run an agent in two modes:

1. Baseline: solve the issue directly.
2. Skill-gated: use `$no-unnecessary-code-change` before editing.

Measure generated diffs, test results, abstention quality, and whether the agent's evidence actually supports the verdict.
