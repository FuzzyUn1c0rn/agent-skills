# Security considerations

Focus on the protection relevant to the user's question. Describe the actor,
the operation, the resource or data involved, and the guarantee the code is
expected to provide. Follow the normal path through its existing controls.
Keep this part of code comprehension scoped to the behavior being explained.

## Explain the protections in context

- **Identity and authority.** Distinguish how the application establishes an
  identity from how it decides whether that identity may perform the operation.
  Explain whose privileges apply when a service or background worker acts on
  someone's behalf.
- **Trust and representation.** Where data crosses a boundary, explain what
  the receiving component assumes. Identify the specific property a parser,
  validator or conversion establishes. A well-formed identifier alone says
  nothing about ownership of the corresponding record.
- **Access and isolation.** Explain where the applicable resource, role or
  tenant restriction comes from. Account for relevant middleware, policy
  services, framework configuration or storage rules when visible. Distinguish
  a defined policy from evidence that this operation uses it.
- **Data handling.** Explain which information is returned, stored, cached,
  logged or passed to another component when relevant. Cover masking,
  retention and error handling to the extent shown. Use synthetic values
  and redact secrets and personal information in examples and diagrams.

## State the limits of the evidence

Explain the observed decision and what the caller sees on success or denial.
If a control depends on deployment settings or a caller outside the supplied
code, identify the missing context. Avoid drawing a system-wide conclusion
from one function or assigning a vulnerability label to an unknown.

For example, a handler may receive a document already scoped to the signed-in
user by a framework binding. If the registration and binding are visible,
explain how that scope is applied. If only the handler is supplied, explain
what it receives and leave the upstream permission decision unverified.
