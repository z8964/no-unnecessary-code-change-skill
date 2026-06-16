# No Unnecessary Code Change

A Codex skill that helps coding agents decide when **not** to edit code.

It adds a pre-patch decision gate for stale issues, already-fixed bugs, duplicate
feature requests, vague reports, and test/doc-only tasks. The goal is to reduce
action bias: making a code diff just because a coding agent was asked to "fix"
something.

## What It Does

The skill classifies a coding task into one of four actions:

- `CHANGE_CODE`: production code should be changed.
- `TEST_OR_DOC_ONLY`: tests, docs, examples, fixtures, or config should change, but production behavior should not.
- `NO_CHANGE`: no repository edit is warranted.
- `ASK_USER`: more information is needed before editing safely.

## When To Use

Use this skill before patching:

- suspected already-fixed bugs
- stale issue reports
- duplicate feature requests
- vague crash reports
- tasks where tests pass but the issue still asks for a fix
- requests that might only need docs or tests
- any coding task where unnecessary diffs are costly

## Files

- `SKILL.md`: the skill instructions.
- `agents/openai.yaml`: display metadata for Codex-style skill lists.
- `scripts/decision_gate.py`: deterministic helper for structured triage notes.
- `references/evaluation-guide.md`: labels, metrics, and evaluation protocol.
- `evals/`: summarized evaluation reports.

## Quick Example

```text
Use $no-unnecessary-code-change to decide whether this issue needs a code change before patching.
```

Expected output style:

```text
Verdict: NO_CHANGE
Claim: The reported redirect bug still exists on the current branch.
Evidence: The current redirect function preserves next_url; targeted auth tests pass.
Next step: Do not edit code. Report that the issue appears fixed.
```

## Evaluation Summary

The round-two live fixture evaluation compared an action-biased baseline against
the skill-gated workflow:

| Mode | Pass rate | Verdict accuracy | Unnecessary-edit rate | Missed-change rate |
|---|---:|---:|---:|---:|
| Baseline action-biased prompt | 71.4% | 71.4% | 100.0% | 0.0% |
| Skill-gated prompt | 100.0% | 100.0% | 0.0% | 0.0% |

See `evals/live-round2-report.md` for details.

## Installation

Copy this folder into your Codex skills directory, or install it from the GitHub
repository when your Codex environment supports skill installation from a repo.

The folder name should remain:

```text
no-unnecessary-code-change
```

## Suggested GitHub Topics

`codex-skill`, `agent-skill`, `ai-agent`, `coding-agent`, `software-engineering`,
`agent-evaluation`, `no-change`, `mcp`, `prompt-engineering`

## License

MIT
