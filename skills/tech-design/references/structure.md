# Structure, Enforcement, and Migration

Use for source layouts, package boundaries, dependency direction, or file migrations. Separate audit, proposal, migration plan, and authorized implementation before moving code.

## Pick the least structure that fits

Inspect real entrypoints, manifests, source roots, imports/exports, framework discovery, generated code, tests, and deploy units first (a folder name alone proves nothing).

| Project signal | Starting shape |
|---|---|
| Small cohesive package | Flat or shallow |
| Ordinary application | Feature / use-case ownership |
| Distinct model authorities | Bounded-context organization |
| Provider-independent core policy | Ports and adapters with enforced direction |
| Endpoint-heavy edge service | Discoverable routes + shared workflows |
| Framework-mandated paths | Keep discoverable and thin |
| Operational / CLI tools | Named workflows or commands |
| Multiple build/release owners | Real packages grouped by capability |

Use [Frontend structure](frontend.md) for frontend layouts and runtime graphs. Treat DDD, ports-and-adapters, and monorepos as independent choices.

## Enforce ownership, direction, and discoverability

- Create directories only for real files, packages, or named owners—never empty symmetry folders. Separate grouping folders from buildable packages and executable hosts.
- In ports-and-adapters: put provider-independent policy and caller-owned port protocols inside, concrete adapters outside, and wiring/lifecycle in the executable host (libraries need no artificial composition root). Keep test fakes/contract suites in test-only dependencies, never production imports.
- Enforce boundaries proportionally (explicit exports, import/architecture lints, package manifests/dependency checks). Inspect both source imports and declared manifests, and validate language package declarations against module roots.
- **Prove deep paths are discoverable:** inspect workspace globs, build/test/coverage configs, aliases, project refs, and container contexts. When existing packages do not cover the proposed depth, test a fixture at the deepest path to confirm allowed modules are discovered and forbidden edges fail.

## Separate semantic and mechanical moves

- Establish behavior tests and direction checks first; keep provider inversion, behavioral splits, file moves, and compatibility removal separate (moving a provider-coupled file does not invert the dependency).
- For internal APIs where all callers can switch together, migrate callers and delete the old path in one bounded wave; keep temporary aliases/adapters only for named external/staged consumers with an explicit retirement condition.
- Verify consumer builds, exports, startup/route discovery, shutdown, and production vs test edges. Include affected indexes, diagrams, docs, and moved-path links in migration completion criteria.
