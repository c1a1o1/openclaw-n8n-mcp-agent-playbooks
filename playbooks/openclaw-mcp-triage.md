# Playbook: OpenClaw + MCP Inbound Triage

1. **Read-only intake**: Validate webhook schema before passing text to the agent.
2. **Classify & score**: Output strict JSON (`intent`, `priority`, `spam_score`, `summary`).
3. **Draft only**: Never auto-send replies to external customers or refund money unattended.
4. **Stop condition**: Terminate after one scoring pass + one draft; require human approval to dispatch.

*Case library & full write-up: [Agent Use Cases](https://www.agentusecases.top/u/n8n-openclaw-inbound-lead-qualification-pipeline)*
