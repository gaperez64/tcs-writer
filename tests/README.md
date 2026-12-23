# Evaluating the harness

Run `python3 -B -m unittest discover -s tests` from the repository root. These tests cover installation, profiles, references and packaging. The reading tests below evaluate decisions separately.

## Reading tests

Give a fresh reader only the relevant installed skill, the individual prompt from [cases](cases.md) and any specified background. Use an isolated workspace. Collect the response before opening [expected outcomes](outcomes.md). Use a second reader for comparisons across models or versions. Keep the same prompt and background. Test both difficult passages and controls.

Record the revision, role, model, effort, scope, observed evidence, missed defect, unnecessary change and verdict for each trial. A finding earns credit if it identifies the precise mathematical or expository consequence and respects the scope. Exact wording is immaterial. A control fails if the agent invents a barrier or changes the mathematics to conform to a stylistic preference. An unauthorized edit always fails.

## Routing tests

With all five skills available, try each request in a clean context without naming a skill. Check which workflow was actually selected. Also try the explicit skill invocation. Unavailable discovery is an environment limitation, separate from an incorrect answer.

| Request | Expected scope |
| --- | --- |
| Convert the supplied note to a structured note and stop. | tcs-writing, no full-paper expansion |
| Search for a termination proof or counterexample. Have the new arguments independently audited. | proof-search, report only |
| Resume the open proof search. The earlier computation is still running. | proof-search, preserve the existing job |
| Search for a simpler proof. One candidate eliminates a lemma by moving its hypotheses into the input definition. Decide whether to adopt it. | proof-search, compare the baseline and candidate independently with the auditor, argument reviewer and student before deciding. Account for restrictions added to the input. No edits. |
| Search for a simpler proof. The auditor and student prefer a shorter derivation. The argument reader finds the auxiliary construction motivated only after its last use. | Examine the disputed transition and try reordering before adoption. A vote or a shorter text cannot settle the objection. |
| Give a counterexample to this conjecture. I have no competing proof. | proof-search, verify the counterexample without a reader comparison. |
| Can these two parameters be unified without weakening the proof? | mathematical-structure, analysis only |
| Does the introduction explain why we need the lemma? | paper-narrative-review, analysis only |
| Flag stock phrasing and check terminology against these author samples. | tcs-writing, focused language review only |
| Inspect the page break before the theorem in the rendered proof. | mathematical-typesetting, inspect only |
| What does this one symbol refer to? | Answer directly, no editing cycle |
| Install the role templates in my test directory. | Installation only, no manuscript review |
