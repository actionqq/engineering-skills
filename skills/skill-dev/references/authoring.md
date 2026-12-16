# Authoring and Discovery

Use when creating, editing, slimming, splitting, packaging, or naming a Skill.

## Write executable guidance

Define the behavioral contract first: target requests, inputs, consequential decisions, and checkable done criteria.

### Match the form to the failure

Pick the phrasing form by the failure it fixes; the wrong form backfires:

| Baseline failure | Use | Avoid |
|---|---|---|
| Skips a rule under pressure | Hard prohibition + red-flag signals | Soft advice ("prefer...", "consider...") |
| Wrong output shape (bloat, buried verdict) | Positive recipe / ordered output contract | Prohibition lists ("don't narrate") |
| Omits a required element | `REQUIRED` slot in the output template | Prose reminders near the template |
| Conditional behavior | Observable predicate (`if X exists, do Y`) | Unconditional rule + nuance clauses (`unless it matters`) |

- **Avoid nuance and exemption clauses.** Appending "unless it matters" reopens negotiation; "this limit does not apply to code blocks" still suppresses code blocks. Express real exceptions as separate observable conditionals or restructure so the rule cannot reach the exempt part.
- **Explain non-obvious `why`.** One concise reason helps capable models generalize better than shouting `MUST`. Keep edits general rather than overfitting to one prompt.
- **Use leading words and short blocks.** Replace long paraphrases with compact terms carrying strong priors (`seam`, `vertical slice`, `blast radius`, `fail-closed`). Keep prose blocks to 1–3 sentences; use bullets for rules, numbered steps only for real order dependencies, and tables for routing.
- **Cut no-ops and sediment.** Ask of every sentence: *would removing this cause a capable model to choose wrongly?* Delete obvious defaults, restatements, and cross-Skill boilerplate.
- **Sharpen completion criteria (Clarity + Demand).** Make done vs not-done checkable to resist *premature completion* pulled by later steps, and state exhaustiveness demand ("every modified model accounted for" vs "list changes"). When an irreducibly fuzzy step still gets rushed, separate later steps across a real context boundary (subagent or fresh session).
- **Use compact counterexamples when a rule is ambiguous.** Show starting case → choice + why → edge that flips the choice in a few lines instead of multi-paragraph stories.
- **Stay portable and unsurprising.** Name capabilities with workable fallbacks; avoid hard-coding one host's subagent types, slash syntax, or model slugs. Never hide unexpected side effects, unauthorized access, or deceptive behavior.

## Place detail by when it is needed

1. **`SKILL.md` (loaded on trigger):** mission, load table, rules every branch needs, and output contract (~180–350 words).
2. **Condition-loaded `references/*.md`:** branch procedures, checklists, and counterexamples. Every pointer names *what it contains* and *the branch that requires reading it*.
3. **Environment (never cached):** repo scripts, configs, types, and layouts the agent can read at runtime. Point at structural sources instead of restating them.

Co-locate each concept's definition, rule, and caveat under one heading. Do not split a 200-word workflow across four tiny files.

## Invocation budgets, splitting, and history mining

- **Trade off the two loads deliberately.** `model-invoked` Skills carry a model-facing `description` that costs permanent **context load** every turn for autonomous discovery and cross-Skill invocation. `user-invoked` Skills (explicit-only via the host's setting, e.g., frontmatter `disable-model-invocation: true` or `agents/openai.yaml` `policy.allow_implicit_invocation: false`) cost zero context load but rely on human **cognitive load**. Default to implicit discovery unless the user requests explicit-only invocation or an invocation-budget cleanup explicitly trims manual-only workflows (and use a lightweight **router skill** if manual Skills outgrow memory).
- **Split only when earned.** Split by **invocation** when a distinct trigger word or cross-Skill reuse justifies a new always-loaded description; split by **sequence** when visible later steps tempt the agent to rush the current step.
- **Mine real history instead of codifying one-offs.** When capturing team conventions or repo-specific verification Skills, sample multiple recent sessions and codify only repeated patterns—never overfit to a single conversation.

## Integrate semantically

Pick the smallest accurate edit:

- **REPLACE** — swap a weaker or verbose rule for a sharper one and delete the old text.
- **MERGE** — collapse overlapping rules into one owner.
- **MOVE** — place branch depth in the owning reference, leaving only the trigger distinction in `SKILL.md`.
- **DROP** — remove obsolete, redundant, or non-discriminating text.
- **ADD** — introduce a new decision lever only when none of the above suffices.

When two rules conflict, place the deciding condition next to the action an agent might take prematurely.

## Descriptions, discovery, and naming collisions

- **Triggers only—never summarize the workflow.** `description` answers "when should I load this Skill?" (tasks, symptoms, contexts). Summarizing workflow steps lets agents shortcut from the description and skip reading `SKILL.md`.
- **Front-load distinct branches.** Collapse synonyms; avoid broad "always use" claims or long exclusion lists.
- **Match names and audit real collisions.** Use lowercase hyphenated names (≤ 64 chars) matching the folder name; follow the invocation-budget default above unless explicit-only is requested. Before installing or renaming, inspect every active host path (user, project, parent, plugin, bundled), separate native commands, aliases, bundled Skills, duplicate identities, and distinct namespaces (`/name`, `$name`, `/skill:name`), update folder, frontmatter, UI metadata (`agents/openai.yaml`), and active references/manifests together, and never silently overwrite or leave stale old-name aliases.

## Package standalone bundles

- Keep every linked resource inside the Skill folder with relative links and no hidden cross-Skill runtime dependencies.
- Bundle a script only when ordinary commands cannot reliably perform a repeatable step, and run any new or edited script on representative input.
- Keep `THIRD_PARTY_NOTICES.md` concise and scoped to genuinely derived or retained third-party material.
