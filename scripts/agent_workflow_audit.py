#!/usr/bin/env python3
"""Zero-dependency auditor for JSON AI agent workflow specifications."""
import argparse
import json
import re

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"sk_live_[A-Za-z0-9]{16,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
]
MUTATING_TYPES = {"write", "delete", "spend", "refund", "send_email", "deploy"}


def audit_spec(spec):
    issues = []
    if not str(spec.get("stop_condition", "")).strip():
        issues.append({"code": "MISSING_STOP_CONDITION", "detail": "Workflow lacks an explicit stop_condition"})
    if not isinstance(spec.get("max_retries"), int) or spec["max_retries"] > 5:
        issues.append({"code": "UNBOUNDED_RETRIES", "detail": "Set integer max_retries <= 5 to avoid runaway loops"})
    if not isinstance(spec.get("timeout_sec"), int) or spec["timeout_sec"] <= 0:
        issues.append({"code": "MISSING_TIMEOUT", "detail": "Set positive integer timeout_sec"})

    for step in spec.get("steps", []):
        name = step.get("name", "unnamed")
        stype = str(step.get("action_type", "")).lower()
        if stype in MUTATING_TYPES and not step.get("human_approval", False):
            issues.append({
                "code": "MISSING_HUMAN_APPROVAL",
                "detail": f"Step '{name}' ({stype}) requires human_approval: true",
            })

    blob = json.dumps(spec)
    for pat in SECRET_PATTERNS:
        if pat.search(blob):
            issues.append({"code": "HARDCODED_SECRET", "detail": f"Detected secret pattern matching {pat.pattern}"})

    return {
        "workflow": spec.get("name", "unknown"),
        "ok": len(issues) == 0,
        "issue_count": len(issues),
        "issues": issues,
    }


def main():
    ap = argparse.ArgumentParser(description="Audit JSON AI agent workflow specs for safety guardrails")
    ap.add_argument("path")
    args = ap.parse_args()
    spec = json.load(open(args.path, encoding="utf-8"))
    res = audit_spec(spec)
    print(json.dumps(res, indent=2))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
