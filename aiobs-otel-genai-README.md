# OpenTelemetry GenAI Collector config (aiobs.cloud)

`aiobs-otel-genai-collector.yaml` — OTLP receiver, deletes every GenAI content
attribute (`gen_ai.input.messages`, `gen_ai.output.messages`,
`gen_ai.system_instructions`, tool arguments/results, retrieval and memory
content) at the export boundary, batches, exports traces to Langfuse
OTLP/HTTP and metrics to a separate endpoint. Secrets via environment
variables: `LANGFUSE_SECRET_KEY`, `LANGFUSE_PROJECT_ID`, `METRICS_OTLP_ENDPOINT`.

Companion article: https://www.aiobs.cloud/opentelemetry-genai-semantic-conventions-llm-spans/
(OpenTelemetry GenAI Semantic Conventions: What to Put on Every LLM Span)

Checked 1 January 2027 against the OpenTelemetry GenAI semantic conventions
(Development status) and Langfuse OpenTelemetry documentation. Validate with
your Collector distribution before production use; the `attributes` processor
delete list should be reviewed whenever the conventions add content keys.
