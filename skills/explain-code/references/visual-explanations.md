# Visual explanations

Choose the smallest diagram that answers a question the prose alone leaves
hard to follow. Skip diagrams for simple calculations and short linear paths.
Use the user's requested format, otherwise use a fenced `mermaid` block.

| Reader's question | Diagram |
| --- | --- |
| Which branch determines the outcome? | Flowchart with the decisive conditions and exits |
| Which component calls or waits for another? | Sequence diagram with calls, responses and deferred work |
| Where does a value change form or cross a trust boundary? | Flowchart with labeled data transfers and grouped components |
| Which events change the object's lifecycle? | State diagram with transitions, guards and terminal states |
| What depends on what? | Dependency graph with a consistent arrow direction |
| How are types or persisted records related? | Class or entity relationship diagram using supported relationships |

Use real identifiers as visible labels. Use simple node IDs and quote labels
with punctuation. Make each arrow's meaning clear. Separate call order from
data movement when combining them would obscure either. Distinguish a possible
event order from a guarantee, and label inferred components or omit them.
Check the drawing against the walkthrough, including important alternate exits.
Keep arithmetic and individual assignments in the prose.
