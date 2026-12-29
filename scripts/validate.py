#!/usr/bin/env python3
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN = ["freeclaudeskills.top", "freecodexskills.top", "freegeminiskills.top", "airichhuman.com", "freetrialaitools.top"]


def main():
    for rel in [
        "README.md",
        "playbooks/openclaw-mcp-triage.md",
        "playbooks/n8n-browser-use-monitor.md",
        "playbooks/a2a-multi-agent-handoff.md",
        "scripts/agent_workflow_audit.py",
    ]:
        fp = os.path.join(ROOT, rel)
        assert os.path.isfile(fp), f"Missing {rel}"
        txt = open(fp, encoding="utf-8").read()
        for bad in FORBIDDEN:
            assert bad not in txt, f"Cross-site leak {bad} in {rel}"
        if rel.endswith(".md"):
            assert "agentusecases.top" in txt, f"Missing companion link in {rel}"

    r_ok = subprocess.run([sys.executable, "scripts/agent_workflow_audit.py", "tests/safe_workflow.json"], cwd=ROOT, text=True, capture_output=True)
    assert r_ok.returncode == 0 and json.loads(r_ok.stdout)["ok"] is True

    r_bad = subprocess.run([sys.executable, "scripts/agent_workflow_audit.py", "tests/unsafe_workflow.json"], cwd=ROOT, text=True, capture_output=True)
    assert r_bad.returncode == 1
    codes = {i["code"] for i in json.loads(r_bad.stdout)["issues"]}
    assert {"MISSING_STOP_CONDITION", "UNBOUNDED_RETRIES", "MISSING_TIMEOUT", "MISSING_HUMAN_APPROVAL", "HARDCODED_SECRET"}.issubset(codes), codes

    print("openclaw-n8n-mcp-agent-playbooks: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
