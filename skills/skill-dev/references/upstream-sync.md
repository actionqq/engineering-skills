# Upstream Sync

Use for studying external Skill repositories, running incremental upstream syncs, or deciding whether to adopt, adapt, or replace a method.

## Sync incrementally first

- **Use existing provenance records first.** Read and update the repository's existing provenance/lock files rather than creating a parallel ledger; create a lightweight per-repo anchor (pinned commit SHA, watched paths, target Skills) only when none exists. Never pin moving branch URLs (`main`).
- **Diff before sweeping.** When a prior pinned commit exists, inspect commits and changed files from `<pinned_commit>...HEAD` first; otherwise start with a targeted read of relevant entrypoints. Browse new repositories only when requested or when an open capability gap calls for it.
- **Inspect real behavior, not titles.** Follow an upstream Skill from trigger to references, scripts, host dependencies, recovery rules, and license. Distinguish full-text reading from sampling or tree listings, and never claim whole-repo coverage from partial reads.

## Compare capability, not names

Map upstream behavior to real user tasks and local decision points. Pick one clear disposition per candidate:

- **Adopt:** use substantially as-is with license and portability checks.
- **Adapt:** pull the deciding lever into an existing local Skill or reference.
- **Replace:** swap out a weaker or heavier local method for the stronger upstream one.
- **Merge:** combine overlapping local and upstream rules under one cleaner owner.
- **Create:** add a new entrypoint only for a distinct trigger, input/output contract, and standalone value.
- **Defer / Reject:** skip with a one-line reason (already covered, host-bound, weak evidence, or unfavorable license).

Positive method value (a sharper decision criterion, leading word, or counterexample) justifies an update even without a prior bug, provided it materially changes executor behavior.

## Strip host policy and prevent bloat

- **Remove accidental workflow policy.** Do not import fixed agent counts, private CLI hooks, hard-coded model slugs, mandatory trackers, auto-commits, or rigid interview rituals unless they match the target operating model.
- **Fight sediment on every sync.** Default to `REPLACE` or `MERGE` rather than appending new paragraphs. Match each absorbed rule's phrasing form to its failure type (see [Authoring](authoring.md#match-the-form-to-the-failure)) within local density targets.

## Record provenance and verify

- Check license terms before copying text or executable assets. Prefer original synthesis for general engineering ideas; keep `THIRD_PARTY_NOTICES.md` concise and scoped to genuinely derived material.
- Update the repo's existing provenance/pin records (with exact commit SHAs), manifest (if capabilities change), and affected links. Never claim runtime gains from a static sync alone.
