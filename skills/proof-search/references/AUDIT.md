# Independent checks and stopping rules

## Check the claim before seeing the proposed argument

For a pivotal result give both `tcs_auditor` instances the exact statement, definitions, hypotheses, permitted dependencies and version. Withhold the proposed proof, previous verdicts, grades and each other's findings. If the source contains the solution, supply an extract first. Obtain both initial reports before disclosing the argument. If a reader has already seen it, use a fresh reader for the independent attempt or disclose the loss of independence.

- **Auditor A** attempts a proof or counterexample to the pivotal lemma. Check quantifier order, shared witnesses, preservation under operations and limits, and every strict decrease.
- **Auditor B** independently attacks the conclusion at its stated generality. Reconstruct the reduction, inspect dependencies for cycles, test edge cases and distinguish existence from effective construction. For algorithms check soundness, completeness and halting separately.

Then give both the same candidate and its actual dependencies. Have them check the written derivation, including compressed steps. For a counterexample, independently verify membership in the claimed class and the failing conclusion. For computations use an independent derivation or a separate certificate check where feasible.

Distinguish a false claim, a missing mathematical argument, an omitted routine step and a presentation concern. Identify the first unsupported implication. The coordinator adjudicates on the evidence. A vote cannot settle the mathematics. Send a precise gap back for repair. Recheck the changed statement, proof and dependent applications, using a fresh challenge for a new pivotal claim.

## Compare simplifications before adoption

Before recommending a simplification or passing it to a writer, obtain three independent assessments. Keep the scientific checks above, including both auditors for pivotal results. Add an argument reviewer and a student in separate contexts for the serious alternatives. One comparison can cover several candidates. Respect explicit limits on delegation or scope.

Give the argument reviewer and student the same baseline, proposed arguments, affected statements and applications, audience and prerequisites. Withhold the search history, intended benefit and other verdicts until each reader reports. Use the installed role briefs when available. For a standalone installation give readers the assignments below.

- **Proof auditor** (`tcs_auditor`). Establish what each argument proves and what mathematical work it removes or adds. Check the consequences for later uses.
- **Argument reviewer** (`tcs_argument`, progression mode). Reconstruct why each proof takes its route. Identify where the need for each new object or change of goal first becomes visible. Flag a detour even if each step is easy to follow. Say whether reordering would suffice or the construction itself needs work.
- **Student** (`tcs_student`, independent comparison). Read each alternative in order with the agreed background. Reconstruct the key step from what is available there. Identify the first difficulty, what must be remembered and which version is easier to follow, with reasons.

Report the mathematical verdict, each reader's assessment and the coordinator's decision separately. Resolve discrepancies at the disputed passage or inference. A shorter proof may move work into a definition or a later application. Retain the baseline if no gain is established. Recheck substantive repairs with the affected readers. A comparison authorizes neither edits nor final manuscript acceptance. If independent readings are unavailable, disclose the limitation and label the comparison provisional.

## Continue or stop

| Evidence | Coordinator's action |
| --- | --- |
| A worker stops after a plan, partial result, negative sample or timeout | Resume the worker with the smallest open step. If necessary replace it with a concise handoff. After a repeated stall change the approach. |
| A worker needs a pending result | Preserve its assignment and any running computation. Advance independent routes. Resume dependent work when the result arrives. |
| A verified example or proof defeats one route | Close that route at the exact failed implication. Test repairs and other live routes. Reopen only with a changed premise, new idea or new evidence. |
| A candidate meets the original goal | Finish independent checks and resolve objections before reporting a verified solution. For simplification state exactly what disappears and what is added. |
| Every planned route has a documented mathematical dead end and no concrete repair remains | End the round with the scoped failures and any remaining open problem. Exhausting these routes alone proves no impossibility theorem. |
| The user stops the work or a real limit prevents further work | Respect the limit. Report unfinished obligations, pending jobs and a restart point as inconclusive. |

At each handoff retain a route's result, supporting evidence, first open step and recomputation instructions only where needed. Retire finished assignments once their results are secured.
