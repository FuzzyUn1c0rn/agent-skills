---
name: delete-comment
description: Audit code comments in this repository, retire them by category, and enforce a comment ban with a shrinking lint baseline. Use for comment cleanup or when invoked as $delete-comment.
---

# Delete comment

## Project setup

<!-- Insert the target scope, language-aware detection, lint and CI commands, baseline and prune workflow, and issue and ADR conventions. -->

## Audit and retire comments

Use the scope above, narrowed by the user's request for this run. Inventory
every code comment, including inline and block comments. Use language-aware
detection to distinguish comments from literals, templates, and embedded
languages. Read surrounding code, tests, and relevant decisions as needed.
Record the file, location, category, and disposition for each comment.

| Category | Meaning | Action |
| --- | --- | --- |
| **Tautology** | Repeats what is already visible in the code. | Delete the comment. |
| **Excuse** | Explains away a hack or workaround that could spread. | File an issue to fix the implementation, or link an existing issue covering it. Record the location, underlying problem, and acceptance criteria before deleting the comment. |
| **Stale** | Describes code or implementation details that are no longer relevant. | Verify the discrepancy and delete the comment. |
| **Decision Record** | Documents an important, non-obvious decision about the code. | Move the context, decision, and consequences into the relevant ADR. Create an ADR if needed. Delete the comment once the ADR carries the rationale. |

Account for required headers and directives that affect compilation, tooling,
or generated output. Preserve their effect through an equivalent mechanism or
a narrow lint exemption. For an audit-only run, stop after the inventory and
report proposed dispositions and estimated source-line savings.
If the issue or ADR cannot be recorded within the authorized scope, keep its
comment in the baseline and report the blocker.

## Create or maintain the lint ratchet

Create or extend a language-aware lint rule that bans comments in the configured
scope. Use the project's maintained lint entry point and CI configuration. If
the current pass covers a smaller section, grandfather comments outside that
section within the configured scope until their own cleanup pass.

- Baseline the existing comments that remain after the initial pass. Track
  each allowance by file and comment content with an occurrence count,
  independent of line numbers.
- Fail lint on new comments, changed comment text, and increases in an
  existing count. A removal elsewhere cannot offset an addition.
- Prune retired allowances when comments are removed. Verify that subsequent
  baseline updates only shrink the existing allowances.

On initial setup, verify that a grandfathered comment passes, a newly added
comment fails, and pruning an allowance prevents reintroduction. Run the
project's relevant checks and inspect the diff for unintended source changes.
Update this skill's project setup with the commands and baseline location
that the next pass needs.

## Estimate and report source-line savings

Estimate how many source lines could disappear if all removable comments in
the original audit scope were deleted. Count each comment-only physical line
once, including lines within block comments. Count comments removed from mixed
code lines separately because those lines remain. State the counting method
and any uncovered files or exempt metadata.

Report the lines removed in this pass, estimated additional lines remaining,
and estimated total. Include category counts, issue and ADR links, remaining
baseline count, and verification results.
