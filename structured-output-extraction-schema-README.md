# Structured-output extraction schema

`structured-output-extraction-schema.json` in this folder is the copy-ready
inbound-email triage schema from the article: intent and urgency enums,
nullable sender/order fields (absence is a legal value, not a guess),
a one-sentence summary, a verbatim evidence quote, and a
`needs_human_review` flag. Every property is `required` and
`additionalProperties` is `false`, as strict structured-output modes expect.

Companion article (provider subsets for OpenAI/Claude/Gemini, the prompt
that goes with the schema, a filled synthetic example, and cost maths):
https://www.bestprompt.art/structured-outputs-json-schema/
