# Playbook: A2A Multi-Agent Support Escalation

1. **Separate privileges**: Triage agent classifies; Billing-Lookup holds read-only DB/API access.
2. **Typed handoff packet**: Forward `ticket_id`, `order_no`, `intent`, and `confidence` via A2A.
3. **Approval boundary**: Any refund, credit, or account mutation routes to a human queue.
4. **Audit trail**: Log full A2A task chain IDs and final human reviewer sign-off.

*Case library & full write-up: [Agent Use Cases](https://www.agentusecases.top/u/google-a2a-multi-agent-support-escalation)*
