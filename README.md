# tcs-writer

Writing and independent review of theoretical computer science papers. Start with a specialist's note, expose the logical structure, complete the proofs and develop the exposition at the pace you choose. Each pass can also run on its own. The default full-paper reader is a first-year TCS doctoral student oriented toward ICALP Track B. These are working preferences, independent of venue rules.

A **skill** is a procedure for a task. A **role** describes the responsibility of a reader or writer. An **agent** is a model instance assigned that responsibility. The **harness** coordinates their inputs, revision order and acceptance checks. This repository supplies instructions and optional agent settings. The client performs delegation.

## Choose a workflow

| Skill | Use |
| --- | --- |
| [proof-search](skills/proof-search/SKILL.md) | Find a new argument, construction or counterexample. |
| [mathematical-structure](skills/mathematical-structure/SKILL.md) | Reconstruct from statements, verify a claim or compare supplied arguments. |
| [mathematical-exposition](skills/mathematical-exposition/SKILL.md) | Assess progression, motivation and precision in a written argument. |
| [tcs-writing](skills/tcs-writing/SKILL.md) | Write in [stages](skills/tcs-writing/references/STAGES.md), coordinate manuscript review or request a specific student, referee or language reading. |
| [mathematical-typesetting](skills/mathematical-typesetting/SKILL.md) | Build an artifact or inspect source and rendered pages together. |

Use the [assignment table](skills/tcs-writing/references/ROUTING.md) for required profiles, optional checks and ambiguous requests. A question about a passage normally calls for an answer alone. A [comparison before adoption](skills/proof-search/references/AUDIT.md#compare-simplifications-before-adoption) separates proof validity, mathematical motivation and what the reader can reconstruct.

## Install

Clone this repository beside your project. You can simply point an assistant to the relevant `SKILL.md` in this checkout. For [skill discovery](https://developers.openai.com/codex/skills/) use the installer from the checkout with Python 3.11 or later, standard library only. Choose one of these alternatives.

```sh
# Preview a full installation in an existing manuscript directory.
python3 install.py --project ../paper --profile research --dry-run

# Install all five skills and optional research agents.
python3 install.py --project ../paper --profile research

# Install only one skill in another project.
python3 install.py --project ../other-paper mathematical-exposition

# Install all skills for your account, without custom agents.
python3 install.py --user
```

The installer copies skills into `.agents/skills/` under the selected directory or home. Omit `--profile` to keep existing agent settings. With the full collection, `--profile research` or `--profile routine` also copies eleven role files to `.codex/agents/`. See [models and effort](MODELS.md). Start a new session in the project and check the skills and agents available there. For a single skill, copying its folder manually also works.

The installer refuses existing destinations. Avoid duplicate skill names across scopes. The installer leaves the paper's instructions, model defaults and manuscript untouched. Existing prompts pointing at [AGENTS.md](AGENTS.md) still route manuscript work to the writing skill. The individual role briefs live inside their skills.

### Updating an earlier installation

The exposition skill is now `mathematical-exposition`. Update existing prompts and both reader profiles (`tcs_argument` and `tcs_precision`) together with the skills. Retire the previous exposition directory after checking for local changes. Compare a fresh install in a temporary directory with the installed files. Preserve customizations and unrelated agents. After confirming the files belong to the earlier distribution, retire its obsolete profiles and replace the old typesetting brief `COPY_EDITOR.md` with `TYPESETTER.md`.

| Old profile | Current assignment |
| --- | --- |
| `tcs_architect` | `tcs_argument` in architecture mode, with statements only |
| `tcs_simplifier` | `tcs_searcher` with the simplification assignment |
| `tcs_copy_editor` | `tcs_typesetter` for rendered mathematics |

For an ordinary argument reading use `tcs_argument` in progression mode. A missing profile or unavailable delegation must be disclosed. Individual skills can still be installed without profiles.

## First requests

> Use $mathematical-structure to compare these supplied proofs. Ask `tcs_auditor` to verify them, `tcs_argument` to compare their progression and `tcs_student` to reconstruct each. Report before editing.

> Use $mathematical-exposition for `tcs_argument` alone. Identify the first point at which the next choice lacks motivation.

> Use $proof-search for a full round. Find a direct termination argument or a counterexample to the proposed bound. Keep the hypotheses fixed, have the pivotal claims independently checked and leave the manuscript unchanged.

> Use $mathematical-structure to reconstruct the argument from the statements, then compare with the proofs. Report only.

> Use $tcs-writing to turn note.tex into structured.tex. Stop at the structured note. Preserve the order and flag missing arguments. Leave note.tex intact.

> Use $mathematical-exposition to assess the introduction against the proofs. Give me independent readings from `tcs_argument` in progression mode and `tcs_precision`. Do not edit.

> Use $tcs-writing for a complete review of this paper with `tcs_scientist`, independent `tcs_student` and `tcs_reviewer`, followed by `tcs_language_editor`. Use the supplied project brief.

> Use $tcs-writing for a language edit of Section 3. Flag stock phrasing and check vocabulary against the supplied samples. Report suggestions only.

> Use $mathematical-typesetting to inspect the rendered pages around the changed theorem. Report layout problems only.

The [worked sequence](examples/staged-writing.md) shows when to stop and what to provide to each reader. The shared writing standards are in [WRITER.md](skills/tcs-writing/references/WRITER.md). The [profile files](profiles/codex) identify the brief to give each reader. The coordinator uses the skill entry points.

## Maintenance

Run `python3 -B -m unittest discover -s tests` and follow the [behavioral evaluation guide](tests/README.md) when changing a workflow. Keep research records and manuscript-specific instructions in the manuscript's own repository.
