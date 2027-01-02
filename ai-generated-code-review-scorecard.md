# AI-generated code review scorecard

Article: https://www.codetalenthub.io/ai-generated-code-review-checklist/
Date: 2027-01-02

Score each section, then total /50. Do not average away a blocking defect.

| Section | What to check | Score |
|---|---|---:|
| Provenance | Prompt/tool/model recorded; generated vs human-edited lines identifiable; licence and copied-code risk checked | /10 |
| Correctness | Requirements traced; edge cases, error paths and invariants reviewed; no invented APIs | /10 |
| Tests | Meaningful unit/integration tests; failure cases covered; tests fail before the fix where applicable | /10 |
| Security | Authn/authz, input validation, secrets, injection, dependency and data-exposure risks checked | /10 |
| Maintainability | Readability, naming, duplication, complexity and documentation are acceptable | /5 |
| Operations | Logging, metrics, rollback, migration safety, performance and failure behaviour are acceptable | /5 |
| **Total** |  | **/50** |

## Security veto

Any critical or high-severity security finding is a veto: do not merge, regardless of the total /50, until it is fixed and re-reviewed. The same applies to leaked secrets, broken authentication/authorisation, or unsafe handling of untrusted input.

## Decision

- [ ] Merge
- [ ] Merge after listed fixes
- [ ] Do not merge (security veto or other blocker)

Reviewer:
PR/commit:
Notes:
