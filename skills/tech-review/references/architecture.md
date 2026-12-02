# Architecture Audit

Use to judge whether architecture investment is warranted or audit a named subsystem. An audit ranks problems and opportunities; it does not auto-implement refactors.

## Gather grounded structural evidence

- Fix the target subsystem or pain point; read active decisions, entrypoints, callers, tests, build/dependency metadata, and relevant git history (distinguishing recurring co-change pressure from one-off mechanical migrations, excluding generated/vendored noise).
- Trace representative flows end to end to map who owns policy, state, sequencing, config, provider shapes, error recovery, lifecycle, and tests. Identify intentionally thin routes, adapters, and composition roots.

## Build bounded, evidence-backed candidates

- Candidate levers: concentrating repeated policy, collapsing pass-through chains, splitting incoherent responsibilities, relocating volatility seams, fixing dependency direction, restoring locality, or exposing hidden errors/effects.
- Every candidate must state: current friction with evidence, why it matters *now*, affected modules, proposed responsibility shift, strongest counterevidence, migration risk, and verification path. Never infer failure from file size, folder depth, or mere code similarity alone.
- **Inlining test for thin layers:** if inlining a layer forces callers to duplicate recovery, translation, or policy, the layer earns its keep.
- For layout audits, inspect actual source roots, package declarations, exports, imports, discovery, and enforcement—compiling inside a well-named folder does not prove architectural compliance.

## Rank honestly and account for full-path cost

- Compare change pressure, caller burden, locality, runtime honesty, test quality, migration cost, reversibility, and strongest objection. Keep recommendation strength separate from evidence confidence; avoid bogus weighted scores.
- "No architecture investment needed now" (plus the signal that would trigger revisiting) is a valid outcome.
- Account for the **entire affected path** (config, adapters, state, compatibility bridges, ops) when claiming complexity reduction. Use diagrams only when they clarify observed vs proposed ownership without hiding uncertainty.
