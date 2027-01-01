# AI agent pricing break-even worksheet (January 2027)

Companion artefact to the Trendix post "AI Agent Pricing in January 2027: Per Resolution vs Per Seat, Priced":
https://www.trendix.tech/ai-agent-pricing-per-resolution-vs-per-seat/

Unit prices checked 1 January 2027 on vendor pricing pages:
HubSpot customer agent $0.50/resolution, Intercom Fin $0.99/outcome,
Freshworks Freddy AI Agent $0.49/session (after first 500 sessions),
Salesforce Agentforce $2/conversation or Flex Credits $500/100k
(20 credits = $0.10 per standard action), copilot seats $29/teammate/month
(Intercom Copilot annual; Freshworks Freddy AI Copilot add-on).
List prices, USD before tax. Re-check before signing — pricing pages change.

## Inputs (from last month's actuals)

```text
conversations_per_month       = ____  # chat + email; price voice separately
outcome_rate_pessimistic      = 0.30
outcome_rate_expected         = ____  # your pilot / sampled estimate
outcome_rate_high             = 0.70
actions_per_conversation      = ____  # Salesforce-style metering only
support_seats                 = ____
minutes_saved_per_resolution  = ____
loaded_cost_per_hour          = ____  # salary + overhead, your number
billable_but_not_solved_share = ____  # from sampling 100 billable outcomes
platform_floor_monthly        = ____  # seats/subscription/minimum, per vendor
```

## AI line at each rate r in {pessimistic, expected, high}

```text
hubspot                 = conversations * r * 0.50
fin                     = conversations * r * 0.99
freddy                  = conversations * 0.49        # flat, after first 500
salesforce_conversation = conversations * 2.00
salesforce_flex         = conversations * actions_per_conversation * 0.10
copilot_seats           = support_seats * 29          # assistance, not resolution
# add platform_floor_monthly to every row before comparing
```

## Crossovers (list prices, 1 Jan 2027)

```text
fin_vs_freddy_rate    = 0.49 / 0.99 = 0.495  # above ~49.5% outcomes, sessions cheaper
hubspot_vs_freddy     = 0.49 / 0.50 = 0.98   # sessions essentially never win on unit price
flex_vs_conversation  = 2.00 / 0.10 = 20     # actions/conversation where flat $2 wins
```

## Effective price per genuinely resolved conversation

```text
effective = unit_price / (1 - billable_but_not_solved_share)
# e.g. Fin at 20% billable-but-not-solved: 0.99 / 0.80 = $1.24 per real resolution
```

## Value check

```text
hours_saved  = conversations * r * minutes_saved_per_resolution / 60
labour_value = hours_saved * loaded_cost_per_hour
verdict      = labour_value - (ai_line + platform_floor_monthly)
# Must stay positive at r = pessimistic and affordable at r = high.
# Outcome pricing charges for success: budget the high-rate month.
```

## Worked example (synthetic team, real prices)

1,000 conversations/month, AI line only, platform floor excluded:

| Model | 30% succeed | 50% | 70% |
|---|---:|---:|---:|
| HubSpot $0.50/resolution | $150 | $250 | $350 |
| Freshworks $0.49/session | $490 | $490 | $490 |
| Intercom Fin $0.99/outcome | $297 | $495 | $693 |
| Salesforce $2/conversation | $2,000 | $2,000 | $2,000 |
| Salesforce Flex, 4 actions/conv. | $400 | $400 | $400 |
| Copilot seats, 5 × $29 | $145 | $145 | $145 |

Definitions matter: Intercom counts silence and procedure handoffs as
outcomes; HubSpot counts no human handoff within 72 hours (and lead
qualification); Freshworks bills the session resolved or not; Salesforce
bills the conversation or each action. Sources are linked in the post.
