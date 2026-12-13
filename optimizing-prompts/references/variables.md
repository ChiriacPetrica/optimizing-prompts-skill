# Variables

## When to use

The user asks to make a prompt reusable, turn it into a template, or extract variables. Adding `{{…}}` slots is the task here, so the "no added placeholders" rule in SKILL.md does not apply. Everything not turned into a slot stays word for word.

## Choose the variables

1. Pick at most 5. Rank candidates by how likely a reuser is to change them: subject first, then count, key action, scene, and style anchor. Skip decorative modifiers.
2. When more than 5 candidates qualify, keep the top 5 and leave the rest as literal text. Do not merge them to squeeze more in.
3. Each variable covers one contiguous piece of the prompt.

## Names

- snake_case: lowercase letters, digits and underscores, never starting with a digit.
- Non-ASCII letters are allowed when the prompt is not in English, so a Spanish prompt may use `{{ciudad}}` or `{{año}}`.
- A name says what the slot is, not what it currently holds: `{{audience}}`, not `{{executives}}`.

## Record each variable

- `original_text`: the exact substring of the input the slot replaces, with the same case and punctuation.
- `occurrence`: which match of that substring is replaced, counting from 1 in reading order. It is 1 unless the same text appears earlier in the prompt as a different use.

## Input that already has placeholders

Tokens already written `{{…}}` stay exactly as they are. Do not re-extract them, rename them or count them toward the 5. Only plain text becomes a new slot. Do not change other syntaxes such as `{name}` or `[DATE]`.

## Output

1. The templated prompt in one fence, sized by the SKILL.md rule.
2. A table: variable | original text | occurrence.
3. Nothing else, apart from the round-trip confirmation that SKILL.md requires.

## Self-check

Replace each slot with its original text, using the occurrence number. The result must equal the input character for character. If it does not, an original text was altered or a slot covers the wrong span: fix it before replying.

## Worked example

Input: `Draft a 6-item checklist for onboarding a new nurse at a rural clinic, in a friendly tone.`

````
```
Draft a {{item_count}}-item checklist for {{task}} at a rural clinic, in a friendly tone.
```
````

| variable | original text | occurrence |
|---|---|---|
| item_count | 6 | 1 |
| task | onboarding a new nurse | 1 |

Round trip: putting `6` and `onboarding a new nurse` back gives the input exactly. "rural clinic" and "friendly tone" stay literal because they are lower in reuse value than the two slots chosen.
