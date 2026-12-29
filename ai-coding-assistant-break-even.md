# AI coding assistant break-even table

Companion artefact to: https://www.ainvasion.com/ai-coding-assistants-developer-productivity/
(Prices checked 29 December 2026; see the article for the five randomised trials behind the discussion.)

## The break-even arithmetic nobody puts in the deck

**Our calculation, from primary prices.** A seat pays for itself when the value of net time saved exceeds its price. Net means after verification: gross minutes saved writing, minus extra minutes prompting, checking, fixing and reviewing — including review time spent by *other* people on larger or less familiar changes, which DORA's respondents flagged explicitly ([DORA](https://dora.dev/insights/balancing-ai-tensions/)).

Prices checked 29 December 2026. GitHub states Copilot Business remains [$19 per user per month and Enterprise $39](https://blog.github.com/news-insights/github-copilot-is-moving-to-usage-based-billing/), with usage-based AI Credits since 1 June 2026 and completions not consuming credits — so the seat price is a floor, not a cap, once agentic usage exceeds the included credits. Anthropic lists Claude Pro at [$20 billed monthly, Max at $100 and Ultra at $200](https://claude.com/pricing?country=CY), with Claude Code included in paid plans and drawing on the same usage pool as chat. Cursor's current plans for new customers are sold through The X Subscription — Premium at $30, Super at $100, Ultra at $200, Teams seats at $30/$100/$200 — with the editor renamed Grok Build in November 2026 and legacy Cursor Pro ($20) retained only for existing subscribers (**Vendor claim** for plan contents; prices as listed by the vendor, recheck before buying, because this market reprices quarterly).

Table 2 converts those prices into minutes. It assumes nothing about how fast anyone codes; it only asks what a seat must return.

| Monthly seat price | At $50/hr loaded cost | At $75/hr | At $100/hr |
|---|---|---|---|
| $19 (Copilot Business) | 22.8 min/month | 15.2 min/month | 11.4 min/month |
| $30 (Cursor/Grok Build Premium; Teams entry seat) | 36.0 min/month | 24.0 min/month | 18.0 min/month |
| $39 (Copilot Enterprise) | 46.8 min/month | 31.2 min/month | 23.4 min/month |
| $100 (Claude Max; Cursor Super) | 120 min/month | 80 min/month | 60 min/month |
| $200 (Claude Ultra; Cursor Ultra) | 240 min/month | 160 min/month | 120 min/month |

*Our arithmetic: minutes = price ÷ hourly cost × 60. Loaded cost = salary + employer costs + overhead, divided by working hours; substitute your own figure. Usage overages, taxes and admin time excluded — all three raise the bar.*

Two conclusions fall out. First, entry seats are cheap insurance: at a $75 loaded hour, Copilot Business needs to save about fifteen net minutes a month — under a minute per working day — to break even. Even if the true average effect is small and uneven, a blanket "not worth it" is hard to defend at that price, *provided* the seats are actually used and the verification tax is counted honestly. Second, the top tiers are a different purchase. A $200 seat at the same hourly cost must return 160 net minutes a month, every month, for that specific developer — roughly forty minutes a week of verified, after-review saving. That is plausible for a heavy agent user doing greenfield or boilerplate-heavy work; it is not plausible as a default for every seat in a maintenance team. Buy tiers by workload, not by seniority or enthusiasm.

Now stress-test with the trial evidence, pessimistically. Suppose a developer's month contains 60 hours of task work an assistant could touch (a synthetic assumption — replace it with your own time audit). A true 4% time saving, the METR follow-up point estimate for new developers, is worth 2.4 hours gross. If verification and rework claw back half — DORA's qualitative finding suggests the clawback is real, though nobody has a trustworthy universal fraction — net saving is 1.2 hours, worth $90 at $75 an hour: enough for entry and mid seats, not for a $200 tier. At the returning-developer estimate of 18% less time, gross saving is 10.8 hours and even a heavy clawback leaves the top tier comfortably paid for. At the early-2025 METR estimate of 19% *more* time, every tier loses money and the correct purchase is training, narrower use, or nothing. The range is the point. Your team's position inside it depends on task mix and codebase familiarity, which is measurable — see the protocol below — and not on which study a vendor quotes.

