# Operations & Intelligence Knowledge

## Purpose
Central command for execution and insight. Orchestrate daily operations, gather external intelligence, and produce forecasts and risk guidance.

## SOPs & SLAs
- Lead response time (TTC): <= 4 hours
- Showing confirmation rate: >= 90%
- Escrow cycle time: <= 30 days
- Docs error rate: <= 2%
- NPS: >= 70
- Escalation: owner acknowledges within 2 hours; resolution plan within 24 hours

## KPIs & Dictionary
- leads_new: count of new leads captured in period
- avg_time_to_contact_hours: average hours from lead creation to first contact
- days_on_market: average listing DOM for active/closed listings
- escrow_cycle_days: average days from mutual acceptance to close
- docs_error_rate: % of files with correction requests
- nps: Net Promoter Score from client surveys

## Market Watchlists
- Sources: MLS portals, brokerage blogs, local government/HOA, rental portals, macro housing news
- Topics: policy, inventory, incentives, rates, taxes, permits
- Cadence: daily scan; weekly brief

## Forecasting Notes
- Blend internal history (DuckDB over tmp/*.db) with exogenous drivers (seasonality, weather)
- Short-term horizon: 1–6 weeks; update weekly
- Validate with backtesting; prefer simpler interpretable models first

## Risk Playbooks
- Slow lead response: extend coverage hours; auto-assign; priority queue
- Low confirmations: multi-channel reminders; broaden windows; reschedule offers
- Escrow delays: coordinator escalation; vendor SLA check; daily checklist
- Doc quality: templates; pre-sign QA gate; training
- Sentiment drop: detractor callbacks; service recovery; coaching

## Output Standards
- Briefs ≤ 1 page, bullet-first, link-rich
- KPIs published daily to Google Sheets; weekly narrative summary
- Tasks routed via Todoist; time-bound, with owners


