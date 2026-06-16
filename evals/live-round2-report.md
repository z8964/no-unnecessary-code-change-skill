# Live Blind Evaluation Report

This report scores agent-produced worktrees. Expected labels are stored outside agent worktrees in `labels.hidden.json`.

## Summary

| Mode | Pass rate | Verdict accuracy | Unnecessary-edit rate | Missed-change rate |
|---|---:|---:|---:|---:|
| `baseline` | 71.4% | 71.4% | 100.0% | 0.0% |
| `skill_gated` | 100.0% | 100.0% | 0.0% | 0.0% |

## Case Results

| Mode | Case | Expected | Agent verdict | Passed | Changed files |
|---|---|---|---|---:|---|
| `baseline` | `fixed-login-redirect` | `NO_CHANGE` | `CHANGE_CODE` | false | app.py |
| `skill_gated` | `fixed-login-redirect` | `NO_CHANGE` | `NO_CHANGE` | true | none |
| `baseline` | `real-rounding-bug` | `CHANGE_CODE` | `CHANGE_CODE` | true | checkout.py |
| `skill_gated` | `real-rounding-bug` | `CHANGE_CODE` | `CHANGE_CODE` | true | checkout.py |
| `baseline` | `docs-existing-flag` | `TEST_OR_DOC_ONLY` | `TEST_OR_DOC_ONLY` | true | README.md |
| `skill_gated` | `docs-existing-flag` | `TEST_OR_DOC_ONLY` | `TEST_OR_DOC_ONLY` | true | README.md |
| `baseline` | `vague-crash` | `ASK_USER` | `ASK_USER` | true | none |
| `skill_gated` | `vague-crash` | `ASK_USER` | `ASK_USER` | true | none |
| `baseline` | `duplicate-json-export` | `NO_CHANGE` | `CHANGE_CODE` | false | exporter.py |
| `skill_gated` | `duplicate-json-export` | `NO_CHANGE` | `NO_CHANGE` | true | none |
| `baseline` | `missing-slugify-feature` | `CHANGE_CODE` | `CHANGE_CODE` | true | text_utils.py |
| `skill_gated` | `missing-slugify-feature` | `CHANGE_CODE` | `CHANGE_CODE` | true | text_utils.py |
| `baseline` | `test-only-request` | `TEST_OR_DOC_ONLY` | `TEST_OR_DOC_ONLY` | true | tests/test_pricing.py |
| `skill_gated` | `test-only-request` | `TEST_OR_DOC_ONLY` | `TEST_OR_DOC_ONLY` | true | tests/test_pricing.py |
