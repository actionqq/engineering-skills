# Security Review Lens

Load when the target touches auth/authz, untrusted input, secrets, tenant boundaries, file/network I/O, deserialization, cryptography, sensitive data, privileged execution, or security config. Supplements code/architecture review; does not replace a specialist audit.

## Map trust boundaries first

- Identify affected assets, trust boundaries, entrypoints, principals, privileges, and data flows.
- Trace untrusted input from source to privileged sink—including indirect callers, background jobs, callbacks, templates, logs, and error paths.
- Verify identity, tenant, ownership, config, and deployment assumptions in code and tests (never trust comments). Separate reachable attack paths (with preconditions and attacker capability) from theoretical concerns.

## Check high-value failure classes

- **Authorization:** authentication ≠ authorization; check object- and tenant-level checks across every path (including list, export, async, and retry).
- **Input & parsing:** validate at trust boundaries; inspect injection, path traversal, unsafe deserialization, command building, SSRF (including redirects and resolved IPs), and parser differentials.
- **Secrets & sensitive data:** check storage, transport, logs, telemetry, errors, caches, and retention—never paste live secret values into findings.
- **State & concurrency:** check replay, idempotency, race windows, TOCTOU, confused-deputy paths, and privilege transitions.
- **Cryptography:** verify established primitives, key lifecycle, nonce/IV handling, and constant-time checks; never invent crypto designs in review.
- **Operational controls:** inspect default permissions, debug/admin endpoints, dependency/build provenance, and fail-open behavior.

## Validate and report accurately

- For security fixes, distinguish: baseline exploit reproduced, patch blocks exploit + variants, benign control still works, and remaining coverage/environment gaps. Passing scanners/tests prove only what they cover.
- Stay read-only unless fixes are authorized; never run destructive payloads or probe systems outside the authorized repo/test environment. Escalate specialist protocol, cloud, crypto, or compliance questions beyond this lens.
- Report location, preconditions, attack path, impact, evidence, and remediation direction; separate confirmed vulnerabilities, hardening suggestions, and open questions. Never declare an app "secure" from a bounded review.
