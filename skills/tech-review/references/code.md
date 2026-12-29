# Code and project standards

## Choose the comparison

Honor explicit endpoints and resolve moving refs to the revisions under review.

- **What did this branch introduce?** Compare the common ancestor (merge base) to the topic tip (`git diff BASE...TOPIC`). Comparing the two tips can make a file deleted only on the target look like an addition on the topic.
- **How do two snapshots differ?** Compare the named endpoints directly (`git diff A B`), even if they diverged.
- **What is still uncommitted?** Inspect staged and unstaged changes and relevant untracked files. For a branch review including local work, add those changes to the branch comparison. A staged-only request stops at the index.

If the intended base cannot be established and different choices would change the verdict, clarify the scope or limit the conclusion to what is verifiable.

## Establish which rules govern the decision

- **Full code or standards review** → read applicable user-supplied standards, repository instructions (including root `AGENTS.md`, `CODING_STANDARDS.md` and `CONTRIBUTING.md` where present), directory guidance and referenced rules.
- **Specific question** → follow the relevant provisions and exceptions.
- **Configuration determines the answer** → check the lint, format, build or CI settings that establish a requirement, exclusion or result. Verify scope by path, language, version and generated status.

Reuse unchanged rules that still apply. Review rule changes against prior requirements and authorized intent. Follow documented precedence and exceptions. Cite both sides of unresolved conflicts and leave affected compliance open. Nearby patterns and preferences alone cannot establish requirements.

## Keep the two questions independent

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?

**Original intent.** Check for omissions, incorrect behavior and extra scope. Look for the original request in supplied material and follow project pointers to the relevant issue, accepted design or decision record. A patch and its tests can agree on the same mistaken assumption. A local design may be absent from a new checkout. Check which revision supersedes which before relying on a plan or review note.

**Missing context.** Name the verified subset. For example, a duplicate charge may be demonstrable from a retry path while the business rule for cancelling an order remains unknown. Ask for the missing source only if it affects a requested decision. A fix diff and a prior report support a scoped recheck, not overall approval.

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.

## Make the verdict checkable

Name the sources and give a supported or explicitly limited conclusion for each question in scope, including on clean reviews. Both verdicts can fit in the opening sentence. Report exceptions below it without listing every passing rule or repeating the verdict in a table.

Distinguish finding no applicable rule from inaccessible sources. Neither verifies compliance. Continue supported checks.

Cite the rule section or configuration key and the conflicting code location. Required rules bind even when tests pass. Recommendations remain advisory absent separate evidence of a defect. A configured check alone cannot prove it passed.

For example, if a package guide requires all writes through its transaction helper, a direct write violates that rule even without a reproduced failure. If the guide exempts migration scripts, a matching migration needs a separate reason to flag it.
