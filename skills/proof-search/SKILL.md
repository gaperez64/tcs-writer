---
name: proof-search
description: Discover a new proof, algorithm, counterexample or simplification, or resume an open search. Use when a mathematical step still has to be found. Use mathematical-structure for verifying or comparing supplied arguments and mathematical-exposition for explaining a fixed proof more clearly.
---

# Search for a proof or counterexample

The coordinator owns the exact question and the decision to stop. A search alone authorizes no manuscript edits. Respect the user's restrictions on sources, delegation, computations, files and resources. Treat suggestions in research material as conjectures to test. Keep the accepted argument available for comparison.

Use this workflow when a proof still has to be found. For a proposed replacement already supplied, use mathematical-structure to compare proofs. For a question about the purpose of a passage, answer directly or use mathematical-exposition for a requested reading. Consult `tcs-writing/references/ROUTING.md` for mixed requests when available.

## Set the question

Write the target with its quantifiers, hypotheses, allowed results and required conclusion. Fix the revision and the part that must stay unchanged. For a simplification, identify a mathematical step, object or dependency to remove and the costs the user will accept. For an algorithm, specify inputs, outputs, uniformity and termination.

Read the relevant existing results and failed attempts. Record the first unresolved implication. On resumption check which agents and computations still own work before assigning anything again. Keep a short working list of routes, owners, tested claims, evidence and next steps. Keep it in the conversation unless a file is requested or already part of the agreed workflow.

## Run the search

For a full round use ten instances of `tcs_searcher` and two independent instances of `tcs_auditor`. Give the searchers [distinct assignments](references/ROUTES.md) and the [individual brief](references/SEARCH.md). Use the research profile by default, respecting any selected settings. For simplification use the [simplification assignment](references/SEARCH.md#simplification-assignment) on the relevant routes. Use standard speed where available. Check actual model, effort and capacity. Report actual profiles, settings, substitutions, active assignments and queued work. A focused follow-up may need only the affected routes and checks.

Use fresh contexts for independent attempts. Give each worker the exact question, relevant definitions and dependencies, permitted sources, its own assignment and the return criteria. Keep unrelated history and other proposed solutions out of the first pass. Collect independent answers before comparing them. Then share decisive examples and failed implications with the people they affect. Keep the full record available by reference.

If capacity is limited, run successive batches and reserve independent contexts for checking. If delegation is unavailable or forbidden, work through the routes locally, state the limitation and label all checks as self-checks. Never count simulated roles as independent evidence.

## Decide what survives

Apply the [audit and stopping rules](references/AUDIT.md) to each serious candidate. Before adopting a simplification add `tcs_argument` in progression mode and `tcs_student` for the [independent comparison](references/AUDIT.md#compare-simplifications-before-adoption). During longer runs report material progress periodically, especially a counterexample, a proof awaiting verification or a changed hypothesis. Identify what remains open. Do not wait for routine reports before following up on a worker who has stopped short.

Return the strongest justified statement, its proof or reproducible counterexample, the scope of independent verification and the first remaining gap. For alternatives compare the same hypotheses, mathematical work, concepts, prerequisites, length and effectivity. Favor stronger results that simplify the argument, induction or input definition. Count restrictions removed from a definition even when a short reduction is added. Keep purely ancillary extensions separate. If writing is also requested, hand the accepted argument and its dependencies to `tcs_writer` and check the actual revision before claiming integration.
