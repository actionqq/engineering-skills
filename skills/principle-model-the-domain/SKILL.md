---
name: principle-model-the-domain
description: "Choose a representation that removes contradictory states or repeated decisions."
---

# Model the Domain

Read in full this session. Stay within the requested scope and format. If **Model the Domain** shaped a decision, name it beside the choice and its evidence once. If specifically requested but inapplicable, explain why.

Encode the domain in a data structure instead of scattering it across conditionals. **The right structure makes invalid states unrepresentable and deletes branches.**

Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map, registry, or discriminated union instead of branching spread across files, a reducer instead of ad hoc mutations, and an index, queue, or normalized collection where the access pattern calls for it.

**Do not force it.** Keep boring code when the shape is clear, local, and unlikely to grow, and distrust an abstraction that adds indirection without removing branches or invalid states.

The sign that you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.
