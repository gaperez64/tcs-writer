---
name: tcs-writing
description: Structure a mathematical note, expand a proof, review idiomatic language and terminology, or coordinate writing and scientific review of a theoretical computer science paper. Use the requested stage and scope. For isolated narrative, structural or typographical reviews use the corresponding focused workflow.
---

# Coordinate mathematical writing

Read the [stage criteria](references/STAGES.md). Use the [project brief](references/PROJECT-BRIEF.md) to recover the objective, requested deliverable, reader, prerequisites, edit authority and revision. Infer what the request and files already establish. Ask only about material uncertainties. A review, comparison or explanation leaves the source untouched. Stop at the requested stage.

For an answer-only conversion of supplied text, return the requested text and flag ambiguities. Perform the relevant checks on the supplied material. Skip file creation, builds, project records and separate approvals unless requested. Give no manuscript-wide verdict. The revision and record procedures below apply to manuscript projects.

## Assign responsibilities

Use the roles required by the request. For a staged expansion, start with the architect, scientist and writer. Verify the structured proof with the auditor and reviewer. Use a developmental student during expansion and an independent student for the full draft. Reserve final acceptance for the fixed paper. Run only the requested stage. For a full review delegate to separate scientist, independent student and adversarial reviewer agents where supported. Keep one writer responsible for edits. For a small correction address the affected text and its dependencies. Do not launch a full review automatically.

If custom agents are configured, use the corresponding roles and supply the installed skill paths explicitly. Give each writing role below its brief, the relevant stage criteria and [writing standards](references/WRITER.md). Restrict the rest of its context as follows.

| Role | Material and responsibility |
| --- | --- |
| [Scientist](references/SCIENTIST.md) | Current manuscript, sources and durable scientific record. Recover full arguments and check consequences of changes. |
| [Writer](references/WRITER.md) | Current source, project constraints, approved mathematics, structural decisions and style samples. Integrate edits. |
| [Developmental student](references/STUDENT.md) | Draft and alternatives. Help diagnose difficult transitions and compare repairs over time. |
| [Independent student](references/STUDENT.md#starting-a-fresh-complete-reading) | Only the reading materials specified in that brief. Use an isolated context without drafting history. |
| [Language editor](references/LANGUAGE_EDITOR.md) | Fixed text, audience, agreed preferences and relevant writing samples. Read in a fresh context for idiom, repetitive phrasing and disciplinary usage. Return recommendations to the writer. |
| [Adversarial reviewer](references/REVIEWER.md) | Fixed manuscript, including appendices. Assess it independently before consulting previous reports for regressions. |

For a structural pass use the mathematical-structure skill if available. Otherwise give a reader the headings, definitions, statements, stated dependencies and central proof ideas alone. Ask them to reconstruct the argument before comparing with the proofs. For a pivotal disputed implication, give a separate auditor the precise claim and hypotheses first. Have them attempt a proof or counterexample before revealing the proposed argument.

When choosing a mathematical simplification, apply the proof-search comparison before the writer integrates it. If that skill is absent, have a proof auditor verify the change, an argument reviewer compare the motivation and progression, and a student independently reconstruct both versions. Collect their findings before sharing verdicts. Reuse a completed comparison of the same arguments.

A separate full narrative pass is optional. Use paper-narrative-review when requested and available. For a full paper revision or review, use the language editor after scientific and reader checks and before typesetting. For a focused language request use that role alone within the requested scope. Keep findings independent of earlier verdicts. Have the writer integrate accepted wording only when authorized. Recheck mathematical changes with the scientist and revised passages with the language editor. Record confirmed terminology preferences in the project brief when authorized.

For requested typography use mathematical-typesetting or check the rendered pages within scope. If an independent role or skill is unavailable, identify the actual checks and limitations. Never represent successive readings in one context as independent.

## Coordinate a revision

1. Freeze the baseline by revision or hash. Preserve user edits, annotations and earlier versions. Use the project's own build and bibliography when relevant.
2. Have the scientist establish any substantive change before editing. Separate missing explanations from gaps in the argument. Keep disputed steps open until justified. For a structural change, settle the order of claims before expanding prose.
3. Have the writer edit only the authorized source. For each substantive objection retain the location, claim, reason, proposed repair and status. For read-only work return the diagnosis instead.
4. Freeze the revised source and render it when applicable. Check that references, statements, proofs and examples still correspond. Have the scientist verify changed mathematics and affected dependencies. Collect requested independent readings before sharing diagnoses. Preserve the user's ordering of checks. When testing whether a reader can reconstruct an algorithm before the proof, collect the [first account](references/STUDENT.md#reconstructing-an-algorithm) before the reader opens the proof.
5. Resolve objections in the manuscript. Follow the [student scope rule](references/STUDENT.md#choose-the-scope-of-the-reading) after repairs. The reviewer checks affected dependencies and rereads the whole work after structural or substantive proof changes. Recheck relevant rendered pages after reflow. An explanation in discussion cannot close a textual objection.
6. Stop when the requested stage has been checked or a specific unresolved issue prevents further progress. Describe the issue and evidence needed. A compilation or reviewer vote supplies no mathematical justification.

## Records and acceptance

Keep records in the paper's workspace. Link the brief, [scientific record](references/SCIENTIST.md#continuity-procedure), revision identifiers, issues, repairs and individual reports. Preserve prior findings under their original versions. For handoff include the current claim, exact pending checks and locations of the arguments. Refer to existing evidence instead of duplicating it.

Report the delivered version, stage, scope actually read, comparison with the previous stage, and remaining objections. A stage verdict covers only its criteria. Full paper acceptance requires scientific verification, independent student coverage under the scope rule and adversarial review of the relevant final text. Report optional review results separately. Distinguish an isolated full reading followed by documented checks from an isolated reading of the final bytes.
