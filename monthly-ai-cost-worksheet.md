# Monthly AI cost worksheet for a small team

Companion artefact to: https://www.trendix.tech/monthly-ai-cost-small-team/
(Prices and scenarios checked 29 December 2026 in the article: $212 lean / $459 typical / $1,290 pessimistic for a synthetic 10-person team.)

The worksheet: price your own stack

Copy this table into a spreadsheet. One row per line of spend — each assistant, each API key or model, each add-on. Fill the first five columns from invoices and vendor admin pages, not from memory.

Line | Vendor / plan / model | Unit price (checked date) | Units | Monthly cost | Active users / tasks | Cost per active user or task | Decision + date

Seats — assistant | e.g. ChatGPT Business Standard, annual | $20/seat (29 Dec 2026) | 8 | 160 | 7 active | 22.86 / active | Reclaim 1 seat, Jan

Seats — premium | e.g. Claude Team Premium, annual | $100/seat (29 Dec 2026) | 2 | 200 | 2 active | 100 / active | Keep, review Mar

API — routing model | e.g. Haiku 5.5 | $0.10 / $0.50 per 1M | 60M in, 12M out | 12 | 20,000 tasks | 0.0006 / task | Cap key at $50

API — agent | model + version | input / output per 1M | tokens in / out | = in×rate + out×rate | completed tasks | cost / completed task | Alert at 2× baseline

Review time | internal | loaded $/hour | hours sampled | hours × rate | outputs checked | cost / checked output | Sample 2%

Credits / discounts | vendor, expiry date | amount + cap | — | negative line | claimed? Y/N | — | Verify quarterly

Three formulas do the work. Seat line: seats × unit price, with annual billing divided by twelve for comparison but the cash month noted separately. API line: (input tokens ÷ 1,000,000 × input rate) + (output tokens ÷ 1,000,000 × output rate), using billed tokens — including reasoning and retries — not the tokens you intended to send. Unit cost: line total ÷ active users for seats, line total ÷ completed tasks for API; a task that failed three times and succeeded once cost four attempts, and your unit economics should say so. Add a pessimistic column by tripling API input and quadrupling output, as in the scenario table, and check the total still fits the budget you would defend to a finance lead. If it does not, the cap and the alert are not optional extras; they are the budget.

First pass, budget forty-five minutes: fifteen to list lines from card statements and admin pages, fifteen to check current unit prices on vendor pages (the links in this post are a starting set, dated 29 December 2026), fifteen to fill the table and pick one decision per line. Later passes are five to fifteen minutes if the rows exist. Anyone promising a two-minute audit is selling the audit, not doing it.


## Scenario summary from the article

| Scenario | Seats (USD/month) | API (USD/month) | Total (USD/month) |
|---|---:|---:|---:|
| Lean | 200 | 12 | 212 |
| Typical | 360 | 99 | 459 |
| Pessimistic | 450 | 840 | 1,290 |

Synthetic team and workload; see the article for sources, assumptions and what is excluded (tax, other SaaS, human review time).
