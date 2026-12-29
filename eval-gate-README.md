# LLM eval gate

Dependency-free merge gate for LLM eval suites: critical cases must pass,
the aggregate pass rate's Wilson lower bound must clear your threshold, and
no case that passed in the approved baseline may regress.

Companion to: https://www.aiobs.cloud/llm-eval-gates-ci/

## Usage

    python eval_gate.py results.json --baseline baseline.json --min-lower-bound 0.80

`results.json` (produced by your eval runner — Promptfoo, DeepEval, Langfuse,
Braintrust, or your own script):

    {"cases": [{"id": "billing-041", "passed": true, "critical": true},
               {"id": "routing-102", "passed": false, "critical": false}]}

`baseline.json` (approved passing case IDs, committed to your repo; changing
it is a reviewed diff):

    {"passed_ids": ["billing-041", "routing-102"]}

Exit codes: 0 = merge allowed, 1 = blocked on quality, 2 = bad/missing input
(also blocks). Missing baseline cases and duplicate IDs block rather than pass.

## Choosing the threshold

Threshold the Wilson lower bound, not the observed rate. Observed 90% on
120 cases has a 95% lower bound of 83.3%; gating at 0.80 leaves headroom for
noise while catching real collapses. See the article for the sizing table.
