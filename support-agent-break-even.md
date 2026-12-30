# AI Support Agent Break-Even Worksheet

Full article: https://www.best-ai-agents.io/ai-support-agent-roi-deflection-vs-resolution/

Inputs (your numbers, not benchmarks):
- N = conversations/month
- a = avoided cost per resolved ticket = cost of the EASY tickets the agent takes, not average ticket cost
- p = price per resolution/outcome
- e = escalation + QA/review cost per unresolved conversation
- F = fixed monthly cost (seats, platform, implementation amortised)

Net monthly saving = N x [ r(a-p) - (1-r)e ] - F, where r = verified resolution rate
(no handoff, no reopen inside your window, CSAT sampled).
Break-even r* = (F/N + e) / (a - p + e).

Worked example (illustrative): N=10,000, a=$4.00, p=$0.99, e=$1.75, F=$2,500 -> r*=42%.
Pessimistic (a=$3.00, p=$1.50, e=$2.50, F=$4,000) -> r*=72.5%.
Deflection without verified resolution is a vanity metric.
