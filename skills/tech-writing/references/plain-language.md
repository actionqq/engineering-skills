# Plain Technical Language

Use when readers are cross-functional, non-native, translating the text, or explicitly requesting plain or controlled technical English. Never simplify away technical precision.

## Plain mode (default)

- Preserve exact code, identifiers, commands, flags, paths, product names, error strings, and normative terms (`MUST`, `SHOULD`, `MAY`)—readability never changes obligation level.
- Put conditions and warnings **before** the instruction they guard, with concrete risks.
- Use one concrete action per procedural sentence when combining actions creates ambiguity; name the responsible actor or system.
- Define unfamiliar domain terms briefly before a step relies on them; unpack dense noun strings into explicit relationships.
- Replace reassuring filler ("easy", "seamless") with concrete facts; use one consistent term per concept.
- Do not enforce rigid word-count limits or grammar bans when natural phrasing is clearer.

## Strict controlled-English mode (explicit request only)

- Apply ASD-STE100 or another named controlled-language standard only when explicitly requested and its authoritative rules are available.
- Keep code literals and normative engineering terms intact. If the full standard, dictionary, or checker is unavailable, label the result best-effort/inspired rather than formally compliant.

## Localization-friendly checks

- Keep modifiers (`only`, `not`) directly next to the word they modify.
- Avoid unclear pronoun antecedents (`this`, `it`, `which` referring to whole clauses).
- Cut idioms, decorative metaphors, and wordplay from procedures.
- Split ambiguous `and`/`or` groupings so only one reading is possible.
