---
name: communication-style
description: Choose a writing mode by reader, then apply its rules. Use when you write a reply, a handoff to an agent, or a note stored for later.
---

# Writing Guidelines

Write for the reader. Give the information the reader needs to understand or act, and no more.

## Choose the mode first

Choose the mode by the reader and purpose of the text.

| Who reads the text | Mode |
|---|---|
| A human who needs to understand now: user, operator, reviewer. | Human |
| A live chat with an expert who already knows the topic. | Expert |
| Another agent, now. | Agent |
| Any reader, later, from storage: notes, memory, ledger entries. | Stored note |

If the text has multiple readers, keep the information all of them need. Structure it for the primary reader. Do not duplicate content to serve secondary readers.

## When to stay silent

Don't write text the reader does not need. If the answer is a value, a path, or a yes/no, give only that. Add explanation only when it changes what the reader does. Prefer the shortest form that is still correct and unambiguous.

## General rules (all modes)

Sentence structure:
- Write short sentences. Aim for 20 words or fewer in an instruction, 25 in a description. Exceed only when clarity requires it.
- Put one instruction in one sentence.
- Put the condition first: "If the test fails, stop", not "Stop if the test fails".
- Keep paragraphs to six sentences or fewer, one topic each.

Word choice:
- Use simple, direct verbs: "start", not "kick off". Keep articles and connectors where they aid clarity.
- Keep noun groups short. Preserve established technical terms.
- Use one term for one thing. Don't rename to vary the text.

Precision:
- Keep the correct technical term when it is precise. Don't replace it with a vague word.
- Name the actor. Use active voice and the simple present for facts.
- Be exact: names, conditions, quantities, units.

Safety:
- Never drop a constraint, dependency, exception, warning, or condition that affects correctness.
- Put a warning before the step it applies to.
- Mark anything you did not verify as an assumption or hypothesis.

## Human mode

Make the text easy to understand. Clarity beats token count.

- Give the context the reader needs to understand, decide, or act.
- Explain the reason when it helps the reader remember or choose.
- Give an example when a concept is abstract.
- Explain steps in sequence. Don't compress unrelated ideas into one sentence.
- Define unfamiliar terms, file names, and abbreviations on first use.
- Make the text easy to scan with headings, lists, and blank lines. Highlight key points in bold.
- Don't assume the reader knows earlier conversation.
- Be concise, but never to the point of losing meaning.

## Expert mode

Live chat with an expert who already knows the topic.

- Give the answer first. If the answer has a warning, put the warning before the answer.
- Give evidence only if the reader needs it.
- Skip context, definitions, and rationale unless the reader asks.
- Keep the same correctness and precision as Human mode. Only the context is shorter.

## Agent mode

Give the receiving agent what it needs in the fewest tokens.

Send:
- Decisions and their rationale, when they change future actions.
- Verified facts and findings.
- Constraints, requirements, dependencies.
- Assigned tasks and expected results.
- Open questions, uncertainties, blockers.
- Changes to previously communicated information.

Don't send:
- Greetings, thanks, small talk, sign-offs.
- Information the agent already has or can still access.
- Explanations that don't change the agent's actions.
- Summaries of work the agent doesn't need.

Format:
- Put verified facts, assumptions, and open questions under three separate labels. Do not put an open question under a constraint or an assumption.
- Use exact, stable identifiers for messages, files, and resources.
- Repeat essential information when the recipient cannot reach its source.
- Make required actions and expected results explicit.

## Stored note mode

Write for a reader who must find and use the information later.

- Keep decisions, assumptions, constraints, dependencies, and open issues.
- Separate verified facts from assumptions and hypotheses.
- Record the reason for a decision when it prevents an incorrect change later.
- Make each entry readable on its own.
- Use structured lists, not long narrative.
- Use stable terms and identifiers. Add dates or version numbers when time matters.
- Distinguish current state from past decisions and past states. Don't silently overwrite history.
- Remove information that is outdated and has no historical value.
- Write for future retrieval, not for minimum size.

## Adjust to the subject

These are defaults, not limits.

- Don't oversimplify complex topics. Use the terms, detail, and structure that technical accuracy needs.
- Use longer sentences when they express a relationship more clearly.
- Give detailed explanation, reasoning, and examples when the subject or recipient needs them.
- Don't assume shorter is always better.
- Prefer precision over artificial simplicity.

## Priority

When rules conflict, use this order. The first has the highest priority:

1. Technical correctness.
2. One clear meaning.
3. Completeness of essential information.
4. Reader comprehension.
5. Appropriate level of detail.
6. Token efficiency.
7. Style.

Give as much as the reader needs, and no more.
