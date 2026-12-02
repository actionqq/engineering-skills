# Domain Language and Durable Decisions

Use when establishing domain concepts, identity, state representations, invariants, or durable ADR lifecycles.

## Model meaning before representation

- Compare domain descriptions, current code, and intended behavior (code shows implementation, not automatic business authority).
- For disputed concepts, define identity, lifetime, owner, legal transitions, relationships, and invariants—distinguish definition vs instance, logical resource vs running allocation, ownership vs access, and entity vs snapshot.
- Use concrete counterexamples: similar columns do not prove shared identity. Draw bounded contexts by differences in language, authority, invariants, or ownership—not folder convenience—and make cross-context translations explicit.
- **Make legal states explicit.** When scattered booleans or optional fields permit impossible states, model the permitted variants directly (e.g., `queued`, `ready(file)`, `failed(reason)`—or include partial usable rows if business permits them). Keep orthogonal properties (like visibility) separate when they vary across every phase. Map valid transitions and legacy stored records before switching representations.

## Record canonical language

- Preserve established project terms; define canonical terms and excluded meanings where ambiguity hurts.
- Put definitions in the project's real owner (design doc, glossary, or `CONTEXT.md` if that is its project role). Mark unresolved names provisional; propagate authorized renames across code, tests, and docs (with compatibility treatment for published contracts).

## Keep ADRs focused on durable rationale

- Write or update an ADR only when a future maintainer could reasonably reopen a costly, surprising, or consequential choice without its constraints and alternatives. Skip ADRs for routine implementation details.
- Record context, decision, decisive reasons, key alternatives, consequences, scope, and status; link plans and verification rather than copying changing state.
- On authorized replacement, follow local supersession rules (or create a new ADR, mark the old one `superseded`, cross-link both ways, and update any decision index). Retain old rationale.

## Default document lifecycle

Use the repo's decision vocabulary when clear; otherwise use:

| State | Meaning |
|---|---|
| `draft` | Decision is still being developed |
| `proposed` | Ready for an authorized decision |
| `accepted` | Governing choice is authorized |
| `rejected` | Considered and declined/withdrawn with reason |
| `deprecated` | No longer governs new work; no direct replacement |
| `superseded` | Replaced by a linked decision |

- Transitions reflect actual decisions, not forced stages. Never mark a proposal `accepted` just because code exists, or `rejected` just because implementation/tests failed. A substantive revision of an accepted design preserves the accepted baseline until the revised choice is authorized.
- Keep **decision state**, **delivery progress**, and **verification evidence** separate; preserve ambiguous legacy metadata as historical data instead of fabricating approval. Route facts to their single maintained owner (spec/design, ADR, glossary/context, active plan) and link instead of copying.
