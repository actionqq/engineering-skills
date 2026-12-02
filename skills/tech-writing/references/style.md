# Writing and Document Structure

Follow the repo's established style first; use these rules as fallbacks and quality checks without reformatting unrelated text.

## Pick the reader's job (Diátaxis)

- **Tutorial:** learn by doing along a controlled path; state starting setup, visible progress per step, and final outcome.
- **How-to:** solve a real task; lead from prerequisites to completion with key branches and recovery.
- **Reference:** dry, complete lookup organized around the described interface (defaults, units, valid combinations, limits, errors).
- **Explanation:** understand *why* a bounded concept works as it does (mechanism, constraints, trade-offs, examples).

Split only when mixed modes blur audience or next action; do not force designs, ADRs, review reports, runbooks, or release notes into these four labels.

## Cut slop and write concrete prose

- **Use exact codebase names.** Write literal symbols, paths, flags, commands, and domain terms; never rotate synonyms.
- **Cut filler and AI tells.** Replace "utilize/leverage" with "use"; cut ceremonial intros, vague praise, marketing words, and phrases that do no work ("in order to", "it is important to note"). Never call steps "simple", "easy", or "quick".
- **Be concrete and active.** Name the actor in present tense; replace "may cause issues" with exact conditions and consequences ("a column rename breaks older readers"). Put the condition/warning *before* the command it guards.
- **Vary rhythm cleanly.** One thought per sentence; split sentences readers must reread. Keep headings informative (one H1 unless format dictates otherwise), numbered lists for sequences, bullets for unordered items, and tables only when shared fields aid comparison.
- **Keep code trustworthy.** Format commands/paths/keys in code font; every snippet must either run as shown or be marked as a fragment, with expected output when the reader needs it to confirm a step succeeded.

## Preserve truth, attribution, and voice

- Never invent or silently strengthen facts, numbers, dates, quotes, causal claims, or opinions while editing. Style samples guide tone/rhythm only—never import their facts or opinions.
- Make the least invasive edit that fits the request; do not turn polishing into rewriting or strip caveats while shortening. One deliberate self-review pass beats ritual rewrites that flatten voice.
- **Separate mechanism, historical motive, and present assessment.** Code proves mechanism; only decision records/PRs prove original motive (a serial queue's current behavior does not prove authors added it to prevent races). Label missing rationale unknown and present-day interpretations as interpretations.
- Never report unrun commands as observed output, or planned behavior as implemented fact.

## Verify cheaply and finish for the cold reader

- Run cheap deterministic checks where available (local links, anchors, documented commands, runnable examples).
- Remove conversation-induced repetition, keep prerequisites next to actions, and link to maintained owners.
- **Check findability vs comprehension:** trace from the reader's real entry point to verify findability; when a live reader is available, ask them to describe their next action in their own words (paraphrase check) before explaining—distinguish missing navigation from ambiguous wording, and never claim reader validation from an author walkthrough alone.
