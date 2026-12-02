# Technology and Reuse Choices

Select on fitness and total ownership cost—not popularity. Building bespoke, reusing current machinery, and doing nothing are valid baselines.

## Right-size the study

- **Local preflight:** inspect existing project, stdlib, framework, and platform capabilities before adding new machinery.
- **Prescribed choice:** verify the named option's exact version, compatibility, maintenance, and project constraints; reopen the market only if a hard constraint fails.
- **Open consequential choice:** compare credible candidates alongside a real bespoke baseline. Skip full studies for small transparent helpers or routine use of existing dependencies.

## Evaluate the whole system and apply hard gates first

- State the job in product terms, hard constraints, non-goals, lifetime/scale, timing, and reversibility. Do not let a vendor's framing redefine the problem.
- Evaluate **hard gates** before trade-offs (`supported`, `failed`, `unknown`, or `supported with mitigation`). Treat `unknown` on a required gate as a blocker, not a pass.
- Compare only decision-changing dimensions: architectural fit, maintenance/support, security/data handling, license/governance, recovery/observability, representative performance, testability, integration effort, time to value, team capacity, and exit cost.
- Count **total ownership**: wrappers, adapters, transitive deps, ops/control planes, migration bridges, and leftover custom code on the adopt side; docs, compatibility, and ongoing maintenance on the build side. Factor delivery schedule honestly.

## Ground external claims in evidence

- Cite exact version/tier, date, source (official docs, release notes, license text, source code, or targeted proof-of-fit), applicability, and uncertainty. Popularity stars never prove fitness.
- Label external claims unverified when offline. Scope any proof-of-fit to the exact decision-changing risk; research never authorizes running untrusted packages, accepting legal terms, or sending project data to external services.

## Deliver a concrete recommendation

- Classify as `adopt`, `adapt`, `combine`, `build`, `defer`, or `keep current`.
- State the strongest objection against your recommendation, why alternatives lost, remaining uncertainty, and what evidence would flip the decision. Prefer the more reversible option on a tie.
- Specify dependency boundary, version/support assumptions, owner, and exit path (for adoption) or bounded maintenance scope (for bespoke builds). Preserve decision authority—a recommendation is not automatically accepted.
