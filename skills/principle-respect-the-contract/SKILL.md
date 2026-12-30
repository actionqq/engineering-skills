---
name: principle-respect-the-contract
description: "Trace a proposed behavior change to its authority and identify affected valid callers."
---

# Respect the contract

Read in full this session. Stay within the requested scope and format. If **Respect the Contract** shaped a decision, name it beside the choice and its evidence once. If specifically requested but inapplicable, explain why.

**What authorizes the change?** Trace a new restriction, fallback or promise to the original request, an accepted decision, a binding rule or a real dependency.

**Who could lose valid behavior?** Trace a previously valid caller through the change. Code, documentation and a test written from the same assumption provide only one reason.

Suppose a fix rejects JSON exports over a CSV delimiter, updates the README and adds a passing test for rejection.

- Only CSV consumes it and no broader rule applies → restore JSON export and correct the README and test. Keep CSV validation.
- The API promises to validate every supplied field → preserve that guarantee even when current callers happen to send valid values.
