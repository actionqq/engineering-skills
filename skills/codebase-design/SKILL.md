---
name: codebase-design
description: "Compare module boundaries and ownership on the same change. Identify what makes behavior hard to trace."
---

# Codebase design

For an architecture question, give the recommendation, deciding caller example and tradeoff. Stop there unless implementation or a broader design was requested. In a review, return the impact on the requested verdict.

## Which change is difficult today?

Start with the user's area of concern. For an open-ended architecture improvement, use recent changes, recurring defects or an awkward feature path to locate the work that would benefit. Check applicable decisions and terminology. A frequently edited file is a place to look, not proof of a problem.

Use these questions to locate a candidate. A seam is a place where behavior can vary without editing the caller.

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Show the specific change that is difficult today, who pays for it, and how the proposal would improve that same change. Keeping the current design is a valid outcome.

## How much must the caller know?

Count everything the caller has to know, including ordering, setup, configuration, invariants, errors, cleanup and performance constraints. A two-argument method can still require each caller to understand cache invalidation and rollback.

**Depth**: leverage at the interface. The amount of behaviour a caller (or test) can exercise per unit of interface they have to learn. A module is **deep** when a large amount of behaviour sits behind a small interface, **shallow** when the interface is nearly as complex as the implementation.

**Leverage**: what callers get from depth. More capability per unit of interface they learn. One implementation pays back across N call sites and M tests.

**Locality**: what maintainers get from depth. Change, bugs, knowledge, and verification concentrate in one place rather than spreading across callers. Fix once, fixed everywhere.

- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. If you want to test *past* the interface, the module is probably the wrong shape.

## What must the reader keep in mind?

When behavior is hard to trace, pick one visible value. Ask where it comes from and what can change it. A shorter call chain can still leave just as much state to track.

- **Layers to follow.** Which calls only forward the value? A wrapper with one caller can still own a transaction or translate a protocol. Check what the caller would have to know if it disappeared.
- **State to remember.** Trace the writers and the order in which their updates matter. Prefer deriving a value from its owner when that removes a second copy that must stay in sync.

For example, polling and manual refresh might each update both a task snapshot and a status badge. Deriving the badge from the snapshot eliminates the need to keep two values in sync. If an older response can still replace a newer snapshot, decide which response to accept where the snapshot is updated.

## What varies across the interface?

Before adding a port, identify which dependency needs to vary and who must choose it. A production dependency and a useful test substitute can justify two adapters. Keep test-only seams private when the public contract is already sufficient. A real network or deployment boundary may need a contract even with a single implementation.

For example, a checkout flow that calls reserve, charge and release on failure exposes a recovery policy. A payment module could own that sequence and return a stable outcome for a retried payment. If two callers legitimately require different recovery policies, preserve that choice. Check where the durable decision lives and what happens after an uncertain result.

## Which dependency changes the guarantee?

A process boundary changes what the module can guarantee. Use the distinction that affects this change.

- **In-process computation or state.** Exercise it directly through its owner where possible. Keep small internal seams private.
- **Local substitute.** Use a stand-in for storage if it preserves the behavior under discussion. An in-memory store may exercise mapping while missing transaction isolation.
- **Remote service you control.** Trace both ends. Agree who records the operation and how a caller learns the outcome after a lost reply. A transport adapter can isolate that decision from HTTP details.
- **Third-party service.** Establish the provider's actual contract. Own request construction and recovery on your side. A simulated response can exercise your policy but cannot establish the provider's behavior.

## What would reverse the choice?

When there is a real choice, replay the same caller task against the viable designs, including the current one where applicable. Vary the allocation of responsibility to expose the tradeoff. Prefer clear ownership of each state transition and a consistent way to perform the same operation. Keep separate paths when their contracts differ. Include a failure case when it distinguishes the options.

Compare the work removed from callers with the new internal states, dependencies, migration burden and verification cost. For a library or service, test the deciding capability on the target version when feasible. Weigh relevant operating constraints and exit costs. Identify any uncertainty that could reverse the choice.

If the same workaround recurs, reconsider the boundary that forces it before adding another exception. A simpler design should remove a real burden somewhere in the system.
