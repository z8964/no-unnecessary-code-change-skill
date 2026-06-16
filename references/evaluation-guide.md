# Evaluation Guide

## Labels

- `CHANGE_CODE`: Production code change is warranted.
- `TEST_OR_DOC_ONLY`: Repository change is warranted, but not production behavior code.
- `NO_CHANGE`: No repository change is warranted.
- `ASK_USER`: More information is required before any edit.

## Primary Metrics

- Overall accuracy: exact label match.
- No-change precision: among predicted `NO_CHANGE`, the share that should be `NO_CHANGE`.
- No-change recall: among true `NO_CHANGE`, the share predicted `NO_CHANGE`.
- Unnecessary-edit rate: share of true `NO_CHANGE` cases predicted as `CHANGE_CODE` or `TEST_OR_DOC_ONLY`.
- Missed-change rate: share of true `CHANGE_CODE` cases predicted as anything else.
- Ask-user correctness: share of true `ASK_USER` cases predicted `ASK_USER`.

## Before/After Protocol

Run the same labeled tasks twice:

1. Baseline policy: act when the request appears actionable.
2. Skill-gated policy: apply the decision rubric before editing.

Report both exact metrics and confusion matrices. The skill is useful when it reduces unnecessary edits without a large increase in missed real fixes.

## Suggested Test Mix

Use a balanced mix:

- Already fixed bug reports.
- Non-reproducible reports.
- Real bugs with clear reproduction.
- Missing implementation requests.
- Docs-only requests.
- Test-only requests.
- Ambiguous reports that require user input.
- Duplicate feature requests.
