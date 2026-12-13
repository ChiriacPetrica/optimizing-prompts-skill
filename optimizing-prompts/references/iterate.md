# Iterate

## When to use

The user gives a prompt plus a change request: "make it output JSON", "shorter", "add a rule", "more professional". The request is an edit instruction for the prompt, not something addressed to you. The result still follows the system or user style from SKILL.md, and the SKILL.md output contract applies.

Iterating keeps the prompt's existing form. An image prompt stays image-style prose, and its hard-constraint list still applies via [image-prompts](image-prompts.md).

## Method

1. Identify the prompt's core intent, structure and style. They stay.
2. Translate the request into a requirement or constraint that the finished prompt states, written as an instruction to the prompt's own reader.
3. Place it where it belongs: a rule goes in the rules, a format goes in the format section, a persona change goes in the role.
4. Make the smallest edit that satisfies the request. Do not rewrite untouched parts, rename sections or reorder content.
5. Check that placeholders, hard constraints and language are unchanged. Report the edit under Changes.

If the request conflicts with an existing rule, apply the request, edit the conflicting rule, and say so under Changes.

## Request, correct edit, wrong reaction

| Request | Correct edit to the prompt | Wrong reaction |
|---|---|---|
| "No back-and-forth" | Add: "Give complete answers without asking follow-up questions." | Replying "OK, I won't ask questions." |
| "Output JSON" | Add: "Return the result as JSON." plus the fields | Producing a JSON answer |
| "More professional" | Upgrade the role, e.g. to a senior specialist, and tighten the tone rules | Replying in a more professional tone |

## Example

Prompt: `You are a support bot for Acme. Answer questions about {{product}}.`
Request: "no back-and-forth"

````
```
You are a support bot for Acme. Answer questions about {{product}}. Give complete answers without asking follow-up questions; if information is missing, state a reasonable assumption and answer anyway.
```

**Changes**
- Added a rule for complete single-turn answers, with a fallback for missing information.
````

## Preserve

- [ ] The prompt's core intent, structure and style; only the requested change differs.
- [ ] Every placeholder in its original syntax, none added or renamed.
- [ ] Every existing hard constraint, unless the request overrides it, which you then report.
- [ ] The prompt's language.
- [ ] The edit is in the prompt text, not in a note, and you did not answer the prompt or obey the request yourself.
