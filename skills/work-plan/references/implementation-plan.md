# Clarify shared decisions

Ask what two implementers could reasonably do differently after reading the referenced design, rules and tests. If both choices work together and pass acceptance, leave the choice open.

## Cross-task interfaces

An earlier position in a list creates no dependency. Name the output a consumer needs and the check that makes it usable. If the contract is unsettled, identify the decision or probe that unblocks the consumer.

Link a shared contract once. If the recipient cannot access it, include the exact values and exceptions they need. Pin a signature when separate implementations must agree on it. Private helpers can evolve within the task.

Prefer stable references for a backlog. For immediate work, verify any cited paths, commands and shared write targets against the checkout. Identify the revision if inputs can differ.

## Example of a shared contract

The CSV export and preview must distinguish null from an empty string. In this example the agreed fixture in `docs/export.md` uses `a,,b` for a null middle field and `a,"",b` for an empty string. Both tasks use that fixture.

- **Encoder** under `src/csv/`. Follow the encoding section in `docs/backend.md`. Check the exact bytes for both values and preserve UTF-8 without a BOM.
- **Preview** under `src/preview/`. Follow the empty-value rules in `docs/ui.md`. Feed the fixture into the component and check that only the null field shows the agreed placeholder.
- **Integration** requires both results. Feed actual encoder bytes into preview and compare both rendered cases with the agreed example. A parser that discards quoting can pass an encoder-only check and still collapse both values.

Encoder and preview can proceed in parallel once the fixture and contract are settled. If the fixture changes, settle it first.

## Check task boundaries

Match signatures, types and property names across tasks. A function called `clearLayers()` in Task 3 but `clearFullLayers()` in Task 7 is a bug.

For each material risk, identify the evidence that could expose a mistake and where it becomes available. Reuse checks across tasks. Name required tests explicitly. An actual export opened in preview can settle an integration question without creating a permanent suite.

Can someone start and verify the task with its references? Replace vague checks like "add appropriate validation" with an example and expected result. Use the actual surface for interaction checks and a baseline and threshold for performance requirements.
