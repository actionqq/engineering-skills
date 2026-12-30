---
name: principle-trace-consumers
description: "Find affected consumers across code, storage, deployment and asynchronous boundaries."
---

# Trace consumers

Read in full this session. Stay within the requested scope and format. If **Trace Consumers** shaped a decision, name it beside the choice and its evidence once. If specifically requested but inapplicable, explain why.

State the assumption the change depends on in a falsifiable sentence. For example, "all consumers treat a missing discount as zero." Find the counterexample that would break the decision.

**Follow the real dispatch path.** Start with direct references and follow the assumption beyond them.

- Renamed field → serialized forms, generated bindings, stored examples and relevant external consumers.
- Permission → identity at the operation, including alternate entry points.
- Shared helper → callers that rely on the old behavior.
- Runtime selection → resolved library version, local patches, effective configuration or framework wiring.
- Callback → can a queued response arrive after cancellation or teardown? A symbol search alone cannot settle event order.

For each plausible consumer inspect a representative input and check what happens. A display that prints zero may be correct while an invoice exporter must omit the field. If two paths share an adapter, verify the adapter before assuming the paths behave alike.

**Know when to stop.** A failing contract test can establish a regression. Search results can identify candidates. An unavailable external client leaves a compatibility question. Distinguish these in the report and stop expanding when another path cannot change the conclusion. For large sets, use a repeatable query and describe its blind spots.
