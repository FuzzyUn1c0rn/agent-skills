---
name: select-subagent-model
description: Choose a model and reasoning effort for delegated work using official OpenAI guidance and the current tool's capabilities. Use when preparing to spawn subagents or when asked to allocate models across subtasks.
---

# Select Subagent Model

Choose settings for the actual delegated task. Preserve explicit model choices, budget preferences, and authorized scope. This skill selects settings; using it alone does not authorize delegation or changes to saved agent configuration.

## Selection priorities

For this user, prioritize accuracy over speed. Among configurations expected to meet the task's quality bar, minimize total token cost. Account for input, reasoning, output, repeated context, retries, review, and repairs using the actual client's pricing or usage accounting. API token prices do not establish Codex subscription usage. Extra latency alone is not a reason to lower effort. Honor later task-specific preferences or hard budgets.

Choose model and effort together for the work, uncertainty, and consequences of missed errors. A stronger model at moderate effort can be appropriate. Favor enough capability initially to avoid foreseeable rework; keep bounded, easily verified tasks economical.

For this user, default to `high` effort whenever Terra is selected, including simple tasks. Lower Terra's effort only for an explicit task-specific preference or hard budget. This is the user's accuracy preference; it does not establish that `high` always outperforms `medium`.

## Choose a model

| Model | Documented fit | Starting effort |
| --- | --- | --- |
| GPT-6 Luna (`gpt-6-luna`) | Clear, repeatable, high-volume work; focused exploration and diagnosed small fixes appear in Codex examples | `high` is the Codex subagent starting recommendation |
| GPT-6.1 Terra (`gpt-6.1-terra`) | Scoped code fixes, visual reasoning, computer use with a defined outcome, concise writing from supplied material | `high` for this user. OpenAI's model-selection guide suggests `medium` for routine Terra tasks. |
| GPT-6.2 Sol (`gpt-6.2-sol`) | Everyday delegated work involving planning, tool use, and verification; the Codex starting choice for most tasks | Inherit from a GPT-6.2 Sol parent or choose effort for the assignment |
| GPT-6.3 Astra (`gpt-6.3-astra`) | Demanding reasoning, coding, and complex professional work | Inherit from a GPT-6.3 Astra parent or choose effort for the assignment |

When the parent uses GPT-6.2 Sol or GPT-6.3 Astra, the Codex subagent guide recommends inheriting its model and reasoning effort as a starting point. Adjust either setting to fit the delegated task, using the table below. Terra's fit comes from the broader model-selection and GPT-6 guides.

## Match implementation and validation to the task

The following choices apply OpenAI's guidance to this user's priorities. They are practical recommendations, not measured rankings or official task-by-task prescriptions.

| Actual assignment | Model and effort to consider |
| --- | --- |
| Mechanical edits, extraction, or a fixed checklist with readily verified outcomes | Luna; `low` or `medium` can suffice for simple operations; retain `high` when tracing or judgment is needed |
| Focused code mapping, documentation lookup, or repeatable fixes with a clear diagnosis | Luna/`high`; prefer Sol if gathering evidence becomes an ambiguous investigation |
| Scoped code fix or bounded implementation following an established pattern | Terra/`high`, including clear local logic |
| Multi-step implementation, uncertain diagnosis, changes across modules or shared state | Sol/`high`; `medium` can suit bounded work with a settled design; `xhigh` for especially difficult interacting constraints |
| Simple UI inspection, a known correction, or a clearly defined desktop or browser workflow | Prefer Terra/`high` with explicit criteria and direct verification |
| Subtle visual comparisons, consistency across UI states, interaction edge cases, corrective feedback | Terra/`high`; consider `xhigh` only for unusually demanding comparisons supported by sufficient evidence |
| Code correctness review, meaningful regression-test design, or validation that must challenge assumptions | Sol/`high` when cross-cutting reasoning dominates; Luna/`high` or Terra/`high` can cover a bounded review matching their strengths |
| Exceptionally difficult reasoning, correctness analysis, architecture, or failure modes with costly consequences | Astra; `medium` can suit bounded judgment-heavy work, `high` for complex logic and edge cases, `xhigh` or `max` for the hardest reasoning |

For research and writing, consider Luna for clear extraction, Terra for supplied-material writing or visual work, Sol for sustained synthesis, and Astra for unusually difficult judgment. Role names such as "implementer," "validator," or "architect" do not determine settings.

Terra is a coding candidate for suitable tasks without images. OpenAI specifically recommends scoped fixes; extending that to small implementation tasks is a candidate to verify on representative work. Prefer Sol or Astra when uncertain requirements, dependencies, or consequences exceed that scope. A small diff can require deep reasoning; a large inventory can remain straightforward.

## Calibrate effort

Use only levels supported by the selected model in the current delegation tool. API defaults and supported levels can differ from Codex or ChatGPT clients. Effort labels do not establish equal capability, accuracy, time, or cost across models.

Adjust the model baselines using the task table and the user's Terra/`high` default. Choose higher effort initially when the task needs substantial assumption checking or edge-case reasoning; failing at a lower level is not a prerequisite. Lower effort can fit straightforward, directly checkable work, subject to explicit user preferences. A short prompt alone does not justify lowering effort, and maximum effort on a cheaper model is not an established substitute for a more capable model.

Higher effort can improve quality but does not guarantee it. Reserve `xhigh` or `max` for especially demanding reasoning. Use `none` or `minimal` only when supported and suitable for a simple operation. Use `ultra` only when supported, respecting delegation rules and added usage. Extra reasoning cannot replace missing evidence or tools.

Consider GPT-6.3 Astra's Persistent mode for a long-running assignment that needs repeated iteration or monitoring and has a clear stopping condition. Use `persistent` only when the current delegation tool supports it for the selected model and the task's usage budget allows it. Persistent mode can use substantially more tokens. In the Responses API, omit fixed reasoning effort when enabling persistent reasoning.

## Prefer Terra for visual verification and defined desktop workflows

Prefer Terra/`high` for delegated visual verification and clearly defined desktop or browser workflows. This includes an independent agent that inspects a developing UI, reports evidence to an implementer, and rechecks corrections. Use the task table for unusually demanding comparisons. This selection reflects the user's preference and applies Terra's documented strengths; it is not a benchmark ranking. Choose another model when Terra lacks the required tools or when unresolved requirements and broader reasoning dominate the assignment.

Supply the accepted design or reference, acceptance criteria, relevant UI states, and screenshots or application access. Require expected versus observed behavior, location or reproduction steps, and supporting evidence. Distinguish requirement violations from design suggestions. Screenshots establish appearance; interaction claims require exercising the application. Follow project presentation and sampling procedures. Use Sol or Astra when unresolved requirements or difficult reasoning across state and architecture dominate the review.

## Select an adversarial reviewer

Choose settings from the task table for independently testing assumptions, finding counterexamples, and tracing consequences. A cheaper implementer with a stronger reviewer can fit a bounded fix whose verification needs deeper reasoning: for example, Luna or Terra implementing, with Sol reviewing. Include review and repair costs when judging the pairing; savings and accuracy remain unmeasured. Use a sufficiently capable implementer initially.

Supply acceptance criteria and raw artifacts for independent assessment. Require evidence-backed findings, distinguish defects from unresolved concerns, and permit clean reviews. Model diversity alone does not establish independence. This guidance selects settings for authorized review; it does not require extra agents or duplicate review rounds.

## Name the subagent

For each new subagent, use `Model | Effort | Description` as its display name. Start with the model's full display name, follow it with the reasoning effort in title case, and end with a short description of the assignment. For example, `GPT-6.3 Astra | High | Review regressions`.

Use the model and effort that will apply to the child, including known inherited or default values. If an inherited value cannot be determined, use `Inherited model` or `Inherited effort` for that segment. If a model default applies and its effort is unknown, use `Default effort`. Keep the selected spawn settings independent of the name formatting.

Use the full format when the spawn tool accepts a free-form display name. If it only accepts a restricted `task_name`, keep the same order and adapt it to the allowed characters, for example `gpt_6_3_astra_high_review_regressions`. Use the readable format when referring to the agent in user-facing updates.

## Apply and evaluate

- Check available model identifiers, effort levels, required tools, and context-inheritance rules before spawning. To inherit both settings in Codex, omit the model and effort overrides and check whether saved agent settings supply either value. If you select a model explicitly and leave effort unset, Codex uses the selected model's default effort when no effort is configured. Pass the intended effort explicitly when overriding that default. A fresh context needs the task, constraints, necessary evidence, and success criteria. Keep evidence sufficient and reports concise to avoid unnecessary repeated context and output.
- If an explicit model is unavailable, distinguish a preference from a hard requirement. Disclose a supported substitution consistent with a preference; ask before proceeding when substitution would violate a hard requirement. Apply the same rule to effort or budget constraints.
- Verify the result against the task: relevant regression checks for code, rendered behavior for UI changes, saved records for computer use, and facts, qualifications, and audience fit for writing. Follow the project's verification requirements.
- Before escalating after failure, determine whether missing inputs, unavailable tools, or unclear scope caused it. Repair those causes first; use more effort or a stronger suitable model when reasoning or capability is the limitation. A failed check alone does not establish that limitation.
- Define the quality bar before comparing settings. For implementation, assess behavior, regressions, and repairs; for validation, assess missed defects, unsupported findings, and evidence quality. Use observed results rather than duplicate evaluation runs for every assignment. For representative comparisons, hold inputs, tools, criteria, and effort constant while comparing models; then vary effort. Reduce cost only while preserving the required accuracy. Explain selections briefly and distinguish source guidance from task-specific judgment.

## Sources and freshness

Checked on 2026-12-12. Recheck the relevant OpenAI guidance when asked for current recommendations, when the available models change, or when documented behavior conflicts with the runtime. Use the current tool's model and effort list for actual availability. If current documentation is unavailable, state when the guidance was last verified.

- [Codex subagent guide](https://learn.chatgpt.com/docs/agent-configuration/subagents#choosing-models-and-reasoning) covers model selection, effort, and inheritance.
- [OpenAI model-selection guide](https://learn.chatgpt.com/docs/model-selection) covers task fit and example effort levels.
- [Codex long-running work guide](https://learn.chatgpt.com/docs/long-running-work?surface=app) covers Persistent mode and its usage trade-offs.
- [GPT-6.3 Astra API model page](https://developers.openai.com/api/docs/models/gpt-6.3-astra) covers the API identifier, fixed reasoning effort, and persistent reasoning.
