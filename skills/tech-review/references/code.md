# Code and project standards

## Establish the rules before judging the code

For each reviewed path, find and read applicable user-supplied standards, repository instructions (including root `AGENTS.md`, `CODING_STANDARDS.md` and `CONTRIBUTING.md` where present), directory guidance and referenced rules. Check relevant lint, format, build and CI configuration for requirements and exclusions. Follow scope by path, language, version and generated status. Expand only for relevant references or affected paths.

Reuse already read rules when unchanged and still applicable. Review rule changes against prior requirements and authorized intent. Follow documented precedence and exceptions. Cite both sides of unresolved conflicts and leave affected compliance open. Nearby patterns and preferences alone cannot establish requirements.

## Review two independent questions

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?

Check for omissions, incorrect behavior and extra scope. Flag unclear intent without inventing requirements.

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.

## Make the verdict checkable

Name sources and give both verdicts even on clean reviews. Distinguish finding no applicable rule from inaccessible sources. Neither verifies compliance. Continue supported checks.

Cite the rule section or configuration key and the conflicting code location. Required rules bind even when tests pass. Recommendations remain advisory absent separate evidence of a defect. A configured check alone cannot prove it passed.

For example, if a package guide requires all writes through its transaction helper, a direct write violates that rule even without a reproduced failure. If the guide exempts migration scripts, a matching migration needs a separate reason to flag it.
