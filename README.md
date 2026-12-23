# tcs-writer

Writing and independent review of theoretical computer science papers. Start with a specialist's note, expose the logical structure, complete the proofs and develop the exposition at the pace you choose. Each pass can also run on its own. The default full-paper reader is a first-year TCS doctoral student oriented toward ICALP Track B. These are working preferences, independent of venue rules.

A **skill** is a procedure for a task. A **role** describes the responsibility of a reader or writer. An **agent** is a model instance assigned that responsibility. The **harness** coordinates their inputs, revision order and acceptance checks. This repository supplies instructions and optional agent settings. The client performs delegation.

## Choose a workflow

| Skill | Use |
| --- | --- |
| [tcs-writing](skills/tcs-writing/SKILL.md) | Coordinate a staged draft or a manuscript review. Read the [stages](skills/tcs-writing/references/STAGES.md) and [project brief](skills/tcs-writing/references/PROJECT-BRIEF.md). |
| [proof-search](skills/proof-search/SKILL.md) | Pursue an open proof, counterexample or new construction through independent searches and adversarial checks. |
| [mathematical-structure](skills/mathematical-structure/SKILL.md) | Reconstruct the proof from statements or test whether a proposed simplification removes mathematical work. |
| [paper-narrative-review](skills/paper-narrative-review/SKILL.md) | Read for progression and precision independently. Review only, or revise when asked. |
| [mathematical-typesetting](skills/mathematical-typesetting/SKILL.md) | Inspect source and rendered pages together. |

Before adopting a mathematical simplification, [compare it with the current proof](skills/proof-search/references/AUDIT.md#compare-simplifications-before-adoption). The proof auditor checks validity, the argument reviewer follows the mathematical motivation, and the student tests what a reader can reconstruct at each step.

## Install

Clone this repository beside your project. You can simply point an assistant to the relevant `SKILL.md` in this checkout. For [skill discovery](https://developers.openai.com/codex/skills/) use the installer from the checkout with Python 3.11 or later, standard library only. Choose one of these alternatives.

```sh
# Preview a full installation in an existing manuscript directory.
python3 install.py --project ../paper --profile research --dry-run

# Install all five skills and optional research agents.
python3 install.py --project ../paper --profile research

# Install only one skill in another project.
python3 install.py --project ../other-paper paper-narrative-review

# Install all skills for your account, without custom agents.
python3 install.py --user
```

The installer copies skills into `.agents/skills/` under the selected directory or home. Omit `--profile` to keep existing agent settings. With the full collection, `--profile research` or `--profile routine` also copies thirteen role files to `.codex/agents/`. See [models and effort](MODELS.md). Start a new session in the project and check the skills and agents available there. For a single skill, copying its folder manually also works.

The installer refuses existing destinations. For an update, preview in an empty directory, compare with local changes, and back up or move the previous copies before reinstalling. Avoid duplicate skill names across scopes. The installer leaves the paper's instructions, model defaults and manuscript untouched. Existing prompts pointing at [AGENTS.md](AGENTS.md) still route manuscript work to the writing skill. The role files now live inside their skills.

To add proof search to an existing four-skill research installation, run `python3 install.py --project ../paper proof-search` and copy just [tcs_searcher.toml](profiles/codex/tcs_searcher.toml) into the project's `.codex/agents/` if absent. The existing auditor profile serves both independent readers.

## First requests

> Use $proof-search for a full round. Find a direct termination argument or a counterexample to the proposed bound. Keep the hypotheses fixed, have the pivotal claims independently checked and leave the manuscript unchanged.

> Use $mathematical-structure to reconstruct the argument from the statements, then compare with the proofs. Report only.

> Use $tcs-writing to turn note.tex into structured.tex. Stop at the structured note. Preserve the order and flag missing arguments. Leave note.tex intact.

> Use $paper-narrative-review to assess the introduction against the proofs. Give me independent argument and precision readings. Do not edit.

> Use $tcs-writing for a complete review of this paper with a scientist, an independent student and an adversarial reviewer. Use the supplied project brief.

> Use $tcs-writing for a language edit of Section 3. Flag stock phrasing and check vocabulary against the supplied samples. Report suggestions only.

> Use $mathematical-typesetting to inspect the rendered pages around the changed theorem. Report layout problems only.

The [worked sequence](examples/staged-writing.md) shows when to stop and what to provide to each reader. The shared writing standards are in [WRITER.md](skills/tcs-writing/references/WRITER.md). See the [scientist](skills/tcs-writing/references/SCIENTIST.md), [student](skills/tcs-writing/references/STUDENT.md), [reviewer](skills/tcs-writing/references/REVIEWER.md), [language editor](skills/tcs-writing/references/LANGUAGE_EDITOR.md) and [copy editor](skills/mathematical-typesetting/references/COPY_EDITOR.md) briefs for their respective checks.

## Maintenance

Run `python3 -B -m unittest discover -s tests` and follow the [behavioral evaluation guide](tests/README.md) when changing a workflow. Keep research records and manuscript-specific instructions in the manuscript's own repository.
