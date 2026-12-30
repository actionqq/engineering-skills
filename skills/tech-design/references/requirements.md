# Behavior and language

Follow the dependency between questions. Decide who owns a reservation before choosing where its expiry is checked. If the outcome is independent of storage, leave storage open. Look for project terms that collapse two distinct events or give one event multiple names.

Use existing decisions to narrow the choices. Group independent questions the user can answer now, give a recommendation and explain what each answer changes. Revisit the dependent choices after the answer. Drop branches that no longer apply. If the user asks for advice on a settled requirement, keep that requirement fixed while comparing implementations.

## Where do the interpretations diverge?

Take one example that both interpretations accept and find the smallest nearby example where they disagree. Walk the actor, starting state, event, resulting state and visible side effects. Use the disagreement to focus a question or recommend a default.

For example, "cancel an order before shipping" could mean before label creation or before carrier pickup. Try a labeled package still on the loading dock. Check current policy and the carrier contract. If pickup is binding, distinguish label creation from custody transfer and decide what happens when cancellation races pickup. An extra status flag cannot settle which event wins.

## Which term carries the decision?

Use names from the project's owning source. If a generic noun has two meanings in the same context, name its owner. A build can succeed while deployment fails. Distinguish build status from deployment status where both appear. Leave “status” alone where the owner is unambiguous. When teams intentionally use a word differently, name the boundary and translate there. Capture the agreed invariant and a concrete acceptance example in the requested answer. Keep proposals distinguishable from established project vocabulary.
