---
name: create-delete-comment-skill
description: Create or update a repository-local $delete-comment skill tailored to that repository's languages, source scope, lint, issue tracker, and ADR conventions.
---

# Create a delete-comment skill

Create or update a repository-local `delete-comment/SKILL.md`. The generated
skill runs the comment audit and cleanup, creates or maintains the lint
ratchet, and estimates source-line savings when invoked.

## Inspect the repository

- Read the repository instructions and follow its skill layout. If it has no
  established location, use `.agents/skills/delete-comment/SKILL.md`.
- Identify the source languages and the scope the user wants the generated
  skill to cover. Use maintained source as the default for a repository-wide
  skill. Record narrower paths and relevant project exclusions.
- Inspect existing lint and CI configuration for language-aware comment
  detection, check commands, and any current baseline or pruning mechanism.
  Identify the right integration point when the ratchet needs to be created
  on first use. Record commands and paths only when the repository supports them.
- Find the issue tracker and ADR conventions. Record verified guidance and
  tell the generated skill to resolve missing conventions when needed.

## Generate and verify

Use the [delete-comment template](assets/delete-comment-template.md). Replace the
template's project setup marker with the verified scope, detection tooling,
lint integration, and issue and ADR conventions. Keep the four categories,
their actions, the ratchet, and the estimate in the generated skill. The
project setup must cover each language in scope or note which detection support
the generated skill needs to establish at first use.

When updating an existing local skill, preserve its repository-specific
decisions and supported configuration. Confirm its name is `delete-comment`,
its paths are relative to the target repository, and the template marker has
been replaced. Report where the skill was written, what source it covers, and
which setup steps it will need on its first run. Finish after writing and
verifying the repository-local skill.
