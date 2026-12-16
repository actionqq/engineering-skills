# Frontend Structure and Runtime Boundaries

Use for browser, native-screen, desktop-web, design-system, and full-stack frontend architecture. Do not copy a backend architecture template just because a server exists.

## Separate roles clearly

Inspect routes/screens, interactive consumers, stores, requests/mutations, schemas, cache keys, tokens, generated clients, runtime markers, and build configs. Distinguish:
- navigation entries vs reused cross-route interactions;
- route UI vs feature UI vs feature-independent visual primitives;
- component, URL, feature, server-cache, and truly global state;
- browser, server, worker, native-shell, and safe shared modules;
- organizational folders vs packages with public boundaries.

## Organize by real ownership

- Small apps: framework routes with colocated private UI, data, and tests are often enough. Extract a feature only when an interaction spans routes, needs an independent owner, or outgrows the route.
- Keep the framework's discoverable route tree intact; add local `ui` / `state` / `api` folders only when they improve navigation.
- Preserve public APIs and import rules for explicitly adopted layered methods (copying folder names without enforcing imports is not the method). Reserve microfrontends for genuine org/deploy boundaries.

## Keep state and data at the narrowest owner

- Local UI state stays local; navigation state lives in URL/router; remote cache stays with its data owner—do not centralize everything into a global store. For state machines/actors, name who creates, persists, and stops them.
- Colocate requests, schemas, mapping, cache keys, invalidation, mutations, and optimistic updates with the owning route/feature; keep shared transport/auth in a named platform capability, and wrap generated clients with owned adapters where provider shapes should not leak.
- Design-system primitives/tokens must never import product features, app stores, or product data clients.

## Enforce the client/server runtime graph

- Server-only modules own secrets, privileged clients, DB/FS access, and server lifecycle. Shared modules must be safe in every importing runtime.
- Enforce via framework markers, explicit exports, dependency rules, and **inspecting the built client bundle**—a folder named `server/` does not stop bundle leakage, and barrel/catch-all exports often pull server code into client chunks or break lazy loading.
- When moving a feature, migrate its tests, styles, fixtures, stories, state, and data together, and verify route discovery, loading/error flows, accessibility, lazy chunks, runtime boundaries, and public imports.
