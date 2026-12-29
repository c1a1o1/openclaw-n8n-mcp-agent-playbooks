# Playbook: n8n + Browser Use Public Change Monitor

1. **Approved URLs only**: Read public pricing or changelog pages on a scheduled n8n cron.
2. **Respect site gates**: Abort cleanly on HTTP 403/429 or bot checks — never bypass challenges.
3. **Diff structured JSON**: Compare plan name, billing cycle, currency, and quota numbers.
4. **Alert on real change**: Suppress cosmetic copy tweaks; post alerts with direct source links.

*Case library & full write-up: [Agent Use Cases](https://www.agentusecases.top/u/browser-use-automated-competitor-price-monitor)*
