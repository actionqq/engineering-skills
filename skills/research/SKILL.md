---
name: research
description: Use when investigating substantive technical questions using primary sources, source code, or bounded engineering experiments—such as resolving conflicting claims, verifying version-specific capabilities, checking design history, or assessing benchmarks.
---

# Technical Research

Answer technical questions with traceable primary evidence and explicit limits. Quality means resolving the deciding uncertainty, not collecting links.

## Load only what the question needs

| Condition | Read |
|---|---|
| Consequential capability/vendor claims, version-dependent support, conflicting/aging sources, multi-source claims, or "why was this designed this way?" | [Evidence practice](references/evidence.md) |
| Assessing benchmarks or running a compatibility, performance, concurrency, or migration probe | [Engineering experiments](references/experiments.md) |

## Core rules

- **Frame an answerable question.** Pin the decision context, hard constraints, and exact evidence that would settle each claim. Investigate verifiable facts first; return `NEEDS_CONTEXT` only when a missing constraint would change the answer—otherwise state explicit assumptions as reversible rulings. Respect a prescribed stack unless evidence proves a hard incompatibility—do not turn a single capability check into a market-wide comparison.
- **Start from the closest primary source.** Inspect local code/config first, then exact release docs, source code, or original papers/data. Read what you cite (search snippets are discovery aids only) and record conditions, versions, and dates alongside URLs.
- **Separate evidence types and challenge provisional answers.** Distinguish official guarantees, source behavior at a pinned revision, experimental observations, and inferences. Actively look for disconfirming evidence (unsupported modes, edge versions, limits) on consequential claims. Explain disagreements via versions, modes, workloads, or config—never average incompatible numbers or fabricate certainty. Offline work supports local facts only, never current external status.
- **Run real probes when experiments are requested.** Preserve the decisive real boundary within authorized scope, deliver runnable artifacts and observed results (not just literature summaries), and keep local observations distinct from production acceptance.
- **Stop when the decision is settled.** Once further searching will not change the call—or one missing fact blocks everything—stop and state the bounded answer plus the exact next check needed. Do not pad with peripheral surveys.
- **Respect write and action scope.** Keep findings/recommendations separate from accepted decisions; edit governing designs/ADRs or save repo research files only when in scope. A research finding never authorizes purchasing, account creation, project installs, production access/changes, or implementation (isolated disposable installs require an explicitly requested probe).

## Output

- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Answer first:** concise conclusion, reasoning, and inline citations (with versions/dates)
- **Experiment artifacts & observations (when probes run):** runnable paths, pinned versions/environment, observed outputs, and untested combinations
- **Conditions & flip triggers:** assumptions, conflicts resolved/unresolved, and what evidence would change the answer
- **Impact / limits:** affected design assumptions, unverified external facts, and any reversible rulings made
