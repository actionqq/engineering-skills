# Combine independent findings

Adversaries find different failures, so the verdict keeps every verified finding, not one adversary's list.

## Give reviewers the same target

Specify the original intent, base, actual revision and relevant uncommitted inputs. Independent reviewers can examine the whole target or cover different risks. Keep initial judgments independent by withholding other reviewers' conclusions. A review alone is read-only. Isolate any authorized probes.

Include the reporting requirement in each brief. Within its assigned scope, each reviewer lists every issue it can prove, not only the first. Return evidence for each and flag any unexamined areas.

For code and tests, require each reviewer to read the standards governing the assigned paths and assess compliance separately from behavior. Include the source locations in the assignment. For a rule violation, request the applicable provision, exceptions and conflicting code. A recommendation alone cannot establish a violation.

For a design, show a concrete example where the proposed contract permits incompatible results or misses the stated goal. For a review focused on reproducing failures, the following brief works in an isolated, authorized environment.

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. No findings is a valid result.

## Verify before grouping

Check each claim against the same snapshot. For a reported reproduction, inspect the command and rerun it where safe, feasible and authorized. Keep a finding when the output shows the failure and the failure breaks the intent. A contract or control-flow trace can also prove a defect. If the evidence is inconclusive, state what would settle it. Distinguish an unexamined area from one checked without findings.

For example, two reviewers propose a lock. A third shows the existing idempotency key already covers concurrent calls, but retries after a timeout generate a fresh key. Test both paths. Keep the retry finding even if only one reviewer identified it. Judge the proposed lock separately.

Merge findings that share a root cause. Resolve disagreements using evidence. Preserve distinct consequences, the strongest supported impact and any unverified part of the requested scope.
