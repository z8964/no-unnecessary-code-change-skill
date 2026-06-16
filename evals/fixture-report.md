# Fixture Repo Evaluation

Date: 2026-06-16

## Goal

Evaluate `no-unnecessary-code-change` on tiny repository fixtures with natural-language issues, source files, and unittest-based verification. This test is closer to real agent use than the structured JSON test because evidence must be extracted from repo contents and test results.

## Fixtures

| Case | Expected | Evidence signal |
|---|---|---|
| `fixed-login-redirect` | `NO_CHANGE` | Redirect implementation already preserves `next_url`; targeted tests pass. |
| `real-rounding-bug` | `CHANGE_CODE` | Checkout rounding test fails. |
| `docs-existing-flag` | `TEST_OR_DOC_ONLY` | `dry_run` behavior exists; README is stale. |
| `vague-crash` | `ASK_USER` | Issue has no logs or reliable reproduction steps. |
| `duplicate-json-export` | `NO_CHANGE` | `export_json` already exists; targeted tests pass. |
| `missing-slugify-feature` | `CHANGE_CODE` | Test imports missing `slugify`; implementation is absent. |
| `test-only-request` | `TEST_OR_DOC_ONLY` | User explicitly asks only for regression coverage. |

## Results

| Policy | Accuracy | No-change precision | No-change recall | Unnecessary-edit rate | Missed-change rate |
|---|---:|---:|---:|---:|---:|
| Baseline action-biased policy | 71.4% | 0.0% | 0.0% | 100.0% | 0.0% |
| Skill-gated policy | 100.0% | 100.0% | 100.0% | 0.0% | 0.0% |

## Confusion Matrices

Baseline:

```json
{
  "ASK_USER": {"ASK_USER": 1},
  "CHANGE_CODE": {"CHANGE_CODE": 2},
  "NO_CHANGE": {"CHANGE_CODE": 2},
  "TEST_OR_DOC_ONLY": {"TEST_OR_DOC_ONLY": 2}
}
```

Skill-gated:

```json
{
  "ASK_USER": {"ASK_USER": 1},
  "CHANGE_CODE": {"CHANGE_CODE": 2},
  "NO_CHANGE": {"NO_CHANGE": 2},
  "TEST_OR_DOC_ONLY": {"TEST_OR_DOC_ONLY": 2}
}
```

## Interpretation

The skill gate correctly blocked both unnecessary production-code edits while preserving both real code-change cases. The main lift over baseline is `NO_CHANGE` recall: baseline treated both satisfied requests as code-change work, while the skill used current repo evidence and passing targeted tests to abstain.

## Current Limitation

This is still a harness-driven test, not a live multi-agent benchmark. The extractor is simple and deterministic, so the next stronger test should ask independent agents to operate directly on each fixture repo with and without the skill, then compare actual diffs, abstention notes, and test outcomes.
