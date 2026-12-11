---
name: explain-code
description: Explain how a function, feature, or codebase works using a concrete example and a walkthrough grounded in the source. Use when the user asks to understand existing code or trace its behavior.
---

# Explain Code

Read the relevant code and enough of its callers or dependencies to answer the question. Start with what the code does and where the behavior begins. Link to the files and lines that support the explanation. Flag any runtime behavior that depends on configuration or inputs you cannot verify.

Walk through one representative input or event from the entry point to the result. Name the functions, branches, and state changes that matter along the way. Match the depth to the user's question and familiarity with the code.

Use a short analogy when it clarifies an unfamiliar concept. Add a compact diagram when it makes the flow, structure, or relationships easier to see. Use arrows, branches, or grouping to show how the parts connect. Leave line-by-line calculations to the walkthrough. Default to a fenced `mermaid` code block unless the user requests another format. Use real code identifiers in the diagram so the reader can map it back to the source.

Call out surprising branches, edge cases, and common gotchas relevant to the code. Look for bug-prone patterns such as off-by-one boundaries, unexpected defaults, shared mutable state, and assumptions about async ordering. For each relevant hazard, point to the code and explain the triggering condition and observable consequence. Distinguish a bug you can establish from a potential failure that depends on an unverified assumption.
