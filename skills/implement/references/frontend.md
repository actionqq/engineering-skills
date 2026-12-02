# Frontend Implementation

Use only when production work includes a user-facing frontend surface (product UI or brand pages). A prior prototype is optional.

## Build from accepted inputs

- Read only the affected surface's requirements, designs, prototype evidence, routes, components, tokens, state/data ownership, and API contracts. Keep settled visual decisions intact.
- For a new surface without a design system, pick a coherent layout, type scale, spacing rhythm, and semantic palette directly—do not require a separate prototype phase unless a consequential choice is unresolved.
- Preserve visual and interaction intent using maintainable component boundaries rather than copying prototype markup literally.

## Preserve experience quality

- **Surface fit:** product UI prioritizes clarity, useful density, consistency, and predictable controls; expressive brand treatments stay on brand surfaces.
- **Hierarchy & system:** express hierarchy through layout, grouping, typography, contrast, spacing, and alignment; reuse sound design-system primitives and semantic tokens.
- **Real states:** implement loading, empty, error, validation, disabled, progress, and long-content states reachable in the affected flow.
- **Accessibility & responsiveness:** use labeled semantic controls, keyboard operation, visible focus, modal focus containment/dismissal/return, non-color status cues, `prefers-reduced-motion` respect, and layout/touch adaptation across supported viewports.

## Enforce production boundaries

- Replace prototype mocks with the project's real request, cache, state, routing, schema, and generated-client owners.
- Keep privileged clients and secrets strictly out of browser imports and bundles.
- **Overlapping actions:** match the flow's semantics—deliver independent clicks even while an earlier request is pending; guard view updates against stale out-of-order responses; deduplicate only identical-intent submissions when the contract demands one effect; support cancellation when offered and roll back optimistic updates on server rejection.

## Verify rendered behavior

- Test critical user flows at the right level and inspect the rendered UI in a browser or UI runner (scoped responsive widths, failure states, likely regressions).
- For narrow copy/token tweaks, verify affected states rather than running a full-app audit; broaden checks when touching shared components or surfacing wider regressions.
- Check bundle, rendering, and network cost when material. If browser/UI verification is unavailable, separate static/build evidence from unverified rendering and interaction.
