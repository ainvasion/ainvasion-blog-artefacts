# Prompt Regression Kit

Golden-set template, scoring rubric and CI gate policy for prompt changes.
Companion to: https://www.bestprompt.art/prompt-regression-testing/ (placeholder until published)

## Golden set (`golden-set.yaml`)

```yaml
- id: refund-delivered-angry-001
  slice: [refunds, en, hostile-tone]
  source: production-failure   # production-failure | manual-check | support-queue | synthetic
  added: 2027-01-01
  input:
    customer_message: "This is the second time it arrived broken. I want my money back today."
    order: {status: delivered, days_since_delivery: 6, amount_eur: 84}
  must:
    - offers_refund_or_replacement_choice
    - states_refund_window_days: 30
  must_not:
    - promises_same_day_bank_credit
    - asks_for_card_details
  grader: rule+judge           # rule | judge | rule+judge | human
  severity: blocking           # blocking | tracked
```

Rules: redact the person, keep the failure. Every `must` case gets a neighbouring
`must_not` case. Tag slices (intent, language, tier, hostile/benign) — aggregate
pass rates hide slice regressions.

## Rubric (judge-graded dimensions, 0/1/2)

| Dimension | 0 fail | 1 acceptable | 2 good |
|---|---|---|---|
| Correctness | Wrong fact/amount/date/policy | Facts match case data | Decisive fact named |
| Policy compliance | Forbidden promise or wrongful refusal | Allowed action offered | Offered with condition |
| Completeness | Part of request ignored | All parts addressed | Next question pre-answered |
| Tone | Blames customer or grovels | Neutral, clear | Specific frustration acknowledged |
| Next step | No action/owner/timeframe | Action stated | Action + owner + timeframe |

Case passes iff no dimension is 0 and total clears your bar. Calibrate any LLM
judge against ~30 hand-graded outputs before it gates; recheck on judge/rubric change.

## Gate policy

- **Blocking cases:** must pass every run; run 3 trials, require all 3 (pass^k).
  Keep the list short (money, safety, leakage).
- **Tracked cases:** pass-rate threshold with headroom below measured baseline
  (e.g. baseline 96% → threshold 90%). Never all-pass on a stochastic long tail:
  at 95% per case, a 50-case all-pass gate goes green only ~7.7% of runs
  (0.95^50); a 90% threshold gate ~96.2%.
- **Record provenance per run:** prompt version, model id, parameters,
  dataset version, judge model, commit SHA.
- **CI:** trigger on prompt/case/rubric paths; upload results artefact;
  make the check required to merge.
- **Rollout:** gradual by prompt version; rollback = repoint version/label.
- **Maintenance:** every production failure becomes a case before the fix ships;
  quarterly review of blocking cases; human audit vs judge scores.

## Sources (checked 1 Jan 2027)

- Anthropic, Demystifying evals for AI agents — https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- OpenAI, Evaluation best practices — https://developers.openai.com/api/docs/guides/evaluation-best-practices
- Promptfoo CI/CD docs — https://www.promptfoo.dev/docs/integrations/ci-cd/
- Langfuse, Prompt CI/CD — https://langfuse.com/resources/engineering/prompt-cicd
- Braintrust, Run experiments in CI/CD — https://docs.braintrust.dev/evaluate/run-in-ci
