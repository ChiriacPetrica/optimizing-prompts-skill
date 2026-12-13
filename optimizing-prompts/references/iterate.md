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

Every hard constraint (ratio, count, "no ..." phrase, format, literal text, language) stays word for word. A hard constraint changes only when the change request explicitly names that constraint and reverses it. In that case, apply the change and add a Changes bullet naming the reversed constraint. A loose request such as "more vivid" or "simpler" never touches a hard constraint.

## Request, correct edit, wrong reaction

| Request | Correct edit to the prompt | Wrong reaction |
|---|---|---|
| "No back-and-forth" | Add: "Give complete answers without asking follow-up questions." | Replying "OK, I won't ask questions." |
| "Output JSON" | Add: "Return the result as JSON." plus the fields | Producing a JSON answer |
| "More professional" | Upgrade the role, e.g. to a senior specialist, and tighten the tone rules | Replying in a more professional tone |

## Example

Prompt: `You are a travel guide for hikers. Recommend trails near {{region}}.`
Request: "no back-and-forth"

````
```
You are a travel guide for hikers. Recommend trails near {{region}}. Give complete answers without asking follow-up questions; if information is missing, state a reasonable assumption and answer anyway.
```

**Changes**
- Added a rule for complete single-turn answers, with a fallback for missing information.
````

## Preserve

- [ ] The prompt's core intent, structure and style; only the requested change differs.
- [ ] Every placeholder in its original syntax, none added or renamed.
- [ ] Every existing hard constraint, word for word, unless the request explicitly names it and reverses it; then say which in Changes.
- [ ] The prompt's language.
- [ ] The edit is in the prompt text, not in a note, and you did not answer the prompt or obey the request yourself.
