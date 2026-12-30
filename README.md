# OpenClaw + n8n + MCP Agent Playbooks

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Use%20Cases-agentusecases.top-1d4ed8)](https://www.agentusecases.top)

Production-ready **agent workflow blueprints** distilled from the top clusters of **2,646+ documented AI agent use cases** — combining **OpenClaw**, **n8n**, **MCP**, **Browser Use**, and **A2A** multi-agent handoffs with a zero-dependency Python workflow safety auditor (`scripts/agent_workflow_audit.py`).

> **Independent Community Playbook Notice**: This repository is an independent MIT-licensed blueprint collection not affiliated with or endorsed by `n8n`, `modelcontextprotocol`, `browser-use`, `a2aproject`, or `obra/superpowers`.

## Why Combine Them?

| Dimension | Raw prompts | Unaudited automations | **OpenClaw + n8n + MCP Playbooks** |
|---|---|---|---|
| Reliability | Single-shot drift | Silent retries / runaway loops | Explicit `stop_condition`, `timeout_sec`, and `max_retries` |
| Security & spend | No guardrails | Unattended refunds / writes | `human_approval: true` enforced on write/spend steps |
| Multi-tool wiring | Brittle glue scripts | Hardcoded tokens | Scoped MCP/A2A contracts audited via Python CLI |
| Proof of demand | Guesswork | Guesswork | Distilled from **728 MCP**, **548 OpenClaw**, and **403 n8n** live cases |

## Quick Start

```bash
git clone https://github.com/c1a1o1/openclaw-n8n-mcp-agent-playbooks.git
cd openclaw-n8n-mcp-agent-playbooks
python3 scripts/validate.py
python3 scripts/agent_workflow_audit.py tests/safe_workflow.json
```

> **More in this category:** Browse **developer & automation agent workflows** (2,646+ total production use cases) on [Agent Use Cases](https://www.agentusecases.top/c/dev).

## Included Playbooks & CLI

- `playbooks/openclaw-mcp-triage.md` — Read-only MCP intake, spam filtering, and human-approved reply drafting.
- `playbooks/n8n-browser-use-monitor.md` — Scheduled public pricing/competitor diffing with zero CAPTCHA bypass.
- `playbooks/a2a-multi-agent-handoff.md` — Least-privilege triage → billing lookup → human escalation chain.
- `scripts/agent_workflow_audit.py` — Zero-dependency Python CLI auditing JSON workflow specs for missing stop conditions, missing approval gates on `write`/`spend` steps, missing timeouts/retries, and hardcoded secrets.
- `scripts/validate.py` — Offline self-test checking unsafe/safe workflow fixtures and strict domain hygiene.

## Verify

```bash
python3 scripts/validate.py
```

## Live Case Library & More

- **Browse All 2,646+ Cases**: [Agent Use Cases Directory](https://www.agentusecases.top/cases)
- **Top Categories**: [Engineering & Code](https://www.agentusecases.top/c/dev) · [Small Business Back Office](https://www.agentusecases.top/c/backoffice)
- **Featured Blueprints**:
  - [Qualify Inbound Leads & Draft Replies with n8n + OpenClaw](https://www.agentusecases.top/u/n8n-openclaw-inbound-lead-qualification-pipeline)
  - [Monitor Competitor Pricing Pages with Browser Use Agents](https://www.agentusecases.top/u/browser-use-automated-competitor-price-monitor)
  - [Route Complex Support Tickets Across Specialist Agents with A2A](https://www.agentusecases.top/u/google-a2a-multi-agent-support-escalation)
- **Submit or Request Custom Builds**: [Submit a workflow](https://www.agentusecases.top/submit) · [Custom agent engineering](https://www.agentusecases.top/custom-dev)
