# Zero-result search recovery scoring sheet

Companion to AIPersonalization: https://www.aipersonalization.cloud/ecommerce-site-search-personalization-zero-results/

Score each zero-result query cluster from your own search log:

```
Score = (V x I x F) / E
V = monthly zero-result volume for the cluster (1-5)
I = purchase intent of the query type (1-5; exact/symptom high, non-product route to help)
F = fixability (5 = synonym/attribute fix, 1 = catalogue gap)
E = effort in half-days (minimum 1)
```

Fix highest scores first. Re-run a frozen query set after each fix to catch
relevance regressions. Break-even before buying a platform: recovered orders =
zero-result sessions x realistic recovery rate x conversion; test pessimistic
assumptions first — if the case only works optimistically, fix queries instead.

Evidence base: Baymard Institute ecommerce search benchmark (170+ sites/apps,
2026) — https://baymard.com/research/ecommerce-search (checked 31 Dec 2026).
Shares in the article are of sites with issues, not of searches.
