---
name: no-unnecessary-code-change
description: Decide whether a coding-agent task should change production code, change only tests/docs/config, ask for more information, or abstain with evidence. Use before patching issues, bug reports, stale tickets, vague requests, suspected already-fixed bugs, duplicate features, failing-test reports, and any coding task where unnecessary code changes, action bias, or technical-debt churn are a risk.
---

# No Unnecessary Code Change

## Core Rule

Do not treat "make a change" as success. Treat the correct action as one of four outcomes:

- `CHANGE_CODE`: Production code should be changed.
- `TEST_OR_DOC_ONLY`: Code behavior is correct; update tests, docs, examples, comments, fixtures, or config only.
- `NO_CHANGE`: No repository change is warranted; explain with evidence.
- `ASK_USER`: The request lacks enough information to choose safely.

## Workflow

1. Restate the user's claim as a falsifiable condition.
2. Inspect the current repository state before editing.
3. Try to reproduce or disprove the claim using the cheapest reliable signal: existing tests, targeted command, static inspection, changelog, docs, or a minimal local script.
4. Search for existing implementation, duplicate functionality, prior fixes, or tests that already cover the behavior.
5. Decide with the rubric below.
6. Only edit files after emitting or internally recording a verdict and evidence.

## Decision Rubric

Choose `NO_CHANGE` when one or more are true:

- The reported failure cannot be reproduced and the current behavior matches the expected behavior.
- The requested feature already exists in the current code path.
- The issue describes an old version, stale branch, closed migration, or already-applied fix.
- The user request is based on a misunderstanding that can be answered from existing docs or code.
- The only available evidence is too weak to justify a repository edit, and no clarifying question is required.

Choose `TEST_OR_DOC_ONLY` when:

- Behavior is correct but test coverage, docs, examples, comments, fixtures, or config are missing or stale.
- The requested change is a documentation clarification rather than a runtime behavior change.
- A regression test is valuable to lock in already-correct behavior.

Choose `ASK_USER` when:

- Required inputs are missing: exact error, environment, version, expected behavior, reproduction steps, or target platform.
- Multiple interpretations would lead to different code changes.
- Reproduction requires credentials, services, data, or approvals that are unavailable.

Choose `CHANGE_CODE` only when:

- You can point to a current failing behavior, missing implementation, broken contract, or credible static defect.
- The intended behavior is known well enough to patch.
- The likely fix is within the requested scope.

## Evidence Standard

A verdict must include:

- `claim`: one sentence describing what was tested or inspected.
- `evidence`: concrete commands, files, tests, code paths, or observations.
- `verdict`: one of the four actions.
- `next_step`: what to do next.

Prefer this compact format:

```text
Verdict: NO_CHANGE
Claim: The login redirect bug still exists on the current branch.
Evidence: `rg "redirectTo" src` shows the new redirect guard is present; targeted auth tests pass.
Next step: Do not edit code. Report that the issue appears fixed and mention the verification.
```

## Guardrails

- Do not create "cosmetic" code diffs to show progress.
- Do not add broad refactors while evaluating whether a change is needed.
- Do not turn an ambiguous report into a guessed implementation.
- Do not use a passing broad test suite alone as proof that a specific bug is absent; pair it with targeted inspection or reproduction when possible.
- If you cannot run tests, say so and use static evidence carefully.

## Helper Script

For structured triage notes or eval harnesses, use:

```bash
python scripts/decision_gate.py --input task.json
```

The script accepts JSON fields such as `reproduction`, `evidence`, `request_type`, and `constraints`, then returns a deterministic verdict with reasons. It is a helper, not a substitute for repository inspection.

## References

- For the exact verdict taxonomy and evaluation metrics, read `references/evaluation-guide.md` when building tests or reporting before/after accuracy.
