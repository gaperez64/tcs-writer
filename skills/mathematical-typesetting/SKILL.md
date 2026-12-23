---
name: mathematical-typesetting
description: Build a specified mathematical document or inspect and repair its rendered typography and layout. For prose and vocabulary use tcs-writing. For how the proof reads use mathematical-exposition.
---

# Inspect the rendered mathematics

For a build alone use `tcs_build` with the [build brief](references/BUILD.md) and stop after reporting the artifact and diagnostics. For a layout or typography review use `tcs_typesetter` with the [typesetter brief](references/TYPESETTER.md). If a fresh rendering is needed, first arrange the authorized build. For other assignments consult `tcs-writing/references/ROUTING.md` when available.

Identify the source, rendering, audience, conventions, page budget and requested page range. A request to inspect leaves the source unchanged.

Inspect the rendered pages, verify each finding against the source and distinguish defects from preferences. If edits are requested, use the least intrusive correction that preserves meaning and respect the designated output. Escalate any change to wording or mathematics. Rebuild and check the affected rendering and dependencies.

Report the actual profiles, any substitutions or unavailable checks, revision, coverage, page locations, actual repairs, remaining issues and any rendering limitation. A log alone cannot establish visual quality.
