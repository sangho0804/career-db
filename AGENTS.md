# Career DB Repository Rules

This repository is a reusable, privacy-conscious workflow for organizing career evidence and preparing applications with AI assistance.

## Source of truth

1. `_career_db/knowledge/` is the verified fact database.
2. `_career_db/extracted/` is conversion output and is never a source of truth by itself.
3. `_career_db/applications/<period>/<company>/sources/` contains application-specific source material.
4. Strategy and drafts must not invent facts absent from verified knowledge or supplied application sources.
5. When sources conflict or personal contribution cannot be established, write `[확인 필요]` instead of guessing.

## Required workflow

1. Put private source files in `career_materials/`.
2. Convert them with `_career_db/scripts/convert_to_md.py`.
3. Run `prompts/00_build_career_db.md` to build or update verified knowledge.
4. Create an application folder and add the job posting and questions under `sources/`.
5. Run prompts `01` through `04` in order, using the runners when convenient.
6. Treat reviews as recommendations. The user decides which revisions to apply.

## Safety and privacy

- Do not commit raw career materials, extracted text, application workspaces, logs, indexes, secrets, or personal identifiers.
- Only fictional `*.example.md` knowledge files are intended for public tracking.
- Do not turn a team result into an individual achievement without direct evidence.
- Do not expand adjacent experience into a skill the user has not used.
- Preserve conditions attached to metrics, dates, authorship, roles, and evaluation results.
- Never delete source images when removing empty image-conversion Markdown.

## Editing rules

- Read the relevant prompt and existing files before editing.
- Preserve user-edited drafts and explicit decisions.
- Create a new draft or review version instead of overwriting prior versions unless the user explicitly requests an overwrite.
- Runners orchestrate prompts; they do not redefine their judgment rules.
- Keep application prose separate from the evidence database: knowledge stores facts, not polished self-introduction copy.
