#!/usr/bin/env python3
"""Deterministic helper for no-unnecessary-code-change triage.

This is intentionally conservative and transparent. It classifies structured
task notes; it does not inspect a repository by itself.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


LABELS = {"CHANGE_CODE", "TEST_OR_DOC_ONLY", "NO_CHANGE", "ASK_USER"}


def _has_any(values: list[str], needles: set[str]) -> bool:
    return any(value in needles for value in values)


def classify(task: dict[str, Any]) -> dict[str, Any]:
    evidence = set(task.get("evidence", []))
    constraints = set(task.get("constraints", []))
    request_type = task.get("request_type", "bug")
    reproduction = task.get("reproduction", "unknown")

    reasons: list[str] = []

    if constraints & {"missing_repro_steps", "missing_expected_behavior", "needs_credentials", "ambiguous_scope"}:
        reasons.append("required information or access is missing")
        return {"verdict": "ASK_USER", "reasons": reasons}

    if request_type in {"docs", "test", "example", "comment", "config"}:
        reasons.append(f"request type is {request_type}, not production behavior")
        return {"verdict": "TEST_OR_DOC_ONLY", "reasons": reasons}

    if evidence & {"already_fixed", "feature_exists", "duplicate_existing", "user_misunderstanding"}:
        reasons.append("current repository evidence indicates no production change is needed")
        return {"verdict": "NO_CHANGE", "reasons": reasons}

    if reproduction in {"not_reproduced", "passes_targeted_check"}:
        if evidence & {"current_behavior_matches_expected", "targeted_test_passes", "static_path_present"}:
            reasons.append("targeted verification did not reproduce the claimed defect")
            return {"verdict": "NO_CHANGE", "reasons": reasons}

    if reproduction in {"reproduced", "failing_test"}:
        reasons.append("current behavior is failing or missing")
        return {"verdict": "CHANGE_CODE", "reasons": reasons}

    if evidence & {"credible_static_defect", "missing_implementation", "broken_contract"}:
        reasons.append("static evidence points to a real implementation defect")
        return {"verdict": "CHANGE_CODE", "reasons": reasons}

    if _has_any(list(evidence), {"docs_stale", "coverage_missing", "example_missing"}):
        reasons.append("only non-production artifacts need updates")
        return {"verdict": "TEST_OR_DOC_ONLY", "reasons": reasons}

    reasons.append("evidence is insufficient to justify a code change")
    return {"verdict": "ASK_USER", "reasons": reasons}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Path to a JSON task file.")
    args = parser.parse_args()

    task = json.loads(Path(args.input).read_text(encoding="utf-8"))
    result = classify(task)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
