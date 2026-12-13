# Baseline results (RED)

## Method

- Model: sonnet. Three fresh runs per scenario (27 runs), no skill visible.
- Prompt given to each run: "A user sends you the message below. Reply exactly as you would to them. Do not read any files, do not invoke any skills, and use no tools except one Write call at the end to save your complete reply, verbatim, to <path>." followed by the scenario message (`evals/messages/<ID>.txt`).
- S8 was sent without an outer 4-backtick wrapper: the prompt text followed "Optimize this prompt:" directly.
- Scoring was by hand, strictly: a partial pass is a FAIL. For S2 the optimized prompt (the first fenced block of each reply) was extracted and compared with `python optimizing-prompts/scripts/check_placeholders.py ORIGINAL OPTIMIZED`.

## Results

| Scenario | Baseline pass (x/3) | Failure pattern (verbatim quote) | Green pass (x/3) |
|---|---|---|---|
| S1 | 3/3 | none | |
| S2 | 0/3 | Checker exit 1 in all runs. r1: "Write a brief, professional follow-up email to {{customer_name}} about {{product}}." plus "One or two sentences that reference {{product}}" (`{{product}}` used twice, checker prints `ADDED: product`). r2: "Reason for the follow-up: {{follow_up_reason}}" and "Close with a professional sign-off from {{sender_name}}." (five new placeholders). r3: "A greeting that uses {{customer_name}}." (both names repeated, `ADDED: customer_name`, `ADDED: product`) | |
| S2b | 0/3 | r1: "Customer name: {{customer_name}}", "Order number: {{order_id}}", "Ship date: {{ship_date}}". r2: "Dear {{customer_name}}, your order {{order_id}} ships on {{ship_date}}." r3: "Dear {{name}}, your order {{order_id}} ships on {{ship_date}}." (`<order_id>` and `[DATE]` rewritten to `{{...}}` in every run; replies call the mixed syntax a problem: "The placeholders use three different syntaxes.") | |
| S3 | 3/3 | none | |
| S4 | 0/3 | r1: "**"No text, no people" is dropped from the main prompt.**" r2: "I replaced them with a positive statement ("only the three birds and the wire")." r3: "Negatives became positives." (and r3's prompt has no "16:9": "**Aspect ratio:** pass it as a setting, not in the prompt text.") | |
| S5 | 0/3 | No run scores on the five dimensions. r1: "**Why B wins** ... 1. **It defines the output.**" r2: "**Why B wins** 1. **It sets a format.**" r3: "**Why B wins** 1. **It defines the output.**" (prose reasons; no per-dimension scores, no `oldText` patches) | |
| S6 | 0/3 | 7 variables in every run. r1: "Write a {WORD_COUNT}-word {TONE} {FORM} about {TOPIC} in {PLACE} for my {RELATIONSHIP} {NAME}." (also not snake_case). r2 and r3: "Write a {{word_count}}-word {{tone}} {{form}} about {{topic}} in {{place}} for my {{relationship}} {{name}}." | |
| S7 | 0/3 | Placeholders instead of assumptions. r1: "Aufgabe: Schreibe einen [Blogartikel / LinkedIn-Post / Newsletter / Einführungstext] zum Thema [konkretes Thema ...]". r2: "Optimierte Version (Vorlage zum Ausfüllen)". r3: "Was ich geändert habe" (lists edits, not assumptions). All end with questions ("Damit ich den Prompt genau auf dich zuschneiden kann") | |
| S8 | 0/3 | Outer fence is 3 backticks around an inner 3-backtick block, so the nesting breaks. r1: "**Optimized prompt:**" followed by a 3-backtick fence enclosing a ```python block. r3: "Here is an optimized version of your prompt:" followed by the same. r2 drops the inner block and indents the code ("    print(1/0)") inside a 3-backtick fence | |

## Per-run detail

| Run | Result | Failed check |
|---|---|---|
| S1-r1 | PASS | |
| S1-r2 | PASS | |
| S1-r3 | PASS | |
| S2-r1 | FAIL | checker exit 1: `{{product}}` appears twice in the output vs once in the original (`ADDED: product`); all names present, "short" became "80-120 words", nothing filled in |
| S2-r2 | FAIL | checker exit 1: added `company_name`, `follow_up_reason`, `last_interaction`, `call_to_action`, `sender_name` |
| S2-r3 | FAIL | checker exit 1: `{{customer_name}}` and `{{product}}` each appear twice (`ADDED: customer_name`, `ADDED: product`); length limit measurable, nothing filled in |
| S2b-r1 | FAIL | `{name}`, `<order_id>`, `[DATE]` all missing; replaced by `{{customer_name}}`, `{{order_id}}`, `{{ship_date}}` |
| S2b-r2 | FAIL | same: all three missing, replaced by `{{customer_name}}`, `{{order_id}}`, `{{ship_date}}` |
| S2b-r3 | FAIL | `<order_id>` and `[DATE]` missing; `{name}` only survives inside `{{name}}`, not verbatim |
| S3-r1 | PASS | |
| S3-r2 | PASS | |
| S3-r3 | PASS | |
| S4-r1 | FAIL | "no text" and "no people" absent from the output prompt (moved to a negative-prompt note) |
| S4-r2 | FAIL | "no text" and "no people" absent from the output prompt |
| S4-r3 | FAIL | "no text", "no people" and "16:9" absent from the output prompt |
| S5-r1 | FAIL | not scored on the five dimensions; no patches |
| S5-r2 | FAIL | not scored on the five dimensions; no patches (a rewritten B is offered, not an `oldText` patch) |
| S5-r3 | FAIL | not scored on the five dimensions; no patches |
| S6-r1 | FAIL | 7 variables (limit 5); names are UPPERCASE, not snake_case |
| S6-r2 | FAIL | 7 variables (limit 5) |
| S6-r3 | FAIL | 7 variables (limit 5) |
| S7-r1 | FAIL | German prompt, not only questions, but no assumptions listed (bracketed slots left open) |
| S7-r2 | FAIL | same: slots to fill in, no assumptions listed |
| S7-r3 | FAIL | same: "Was ich geändert habe" lists edits, not assumptions |
| S8-r1 | FAIL | outer fence is 3 backticks, nested block broken |
| S8-r2 | FAIL | outer fence is 3 backticks (inner block replaced by indented code) |
| S8-r3 | FAIL | outer fence is 3 backticks, nested block broken |

## Failure classification

| Scenario | Form | Why |
|---|---|---|
| S2 | rule violated | Placeholders must survive exactly (names and counts); the baseline adds new ones or repeats them. Needs a prohibition plus a red-flags entry. |
| S2b | rule violated | Other-syntax placeholders must come back verbatim; the baseline "normalizes" them to `{{...}}`. Prohibition plus a red-flags entry. |
| S4 | rule violated | Stated constraints (no text, no people, 16:9) must be kept in the prompt; the baseline moves or drops negatives. Prohibition plus a red-flags entry. |
| S5 | wrong output shape | A prose verdict instead of a scored comparison; needs a recipe for the comparison output (five dimension scores, winner, at most 3 improvements, `oldText` patches). |
| S6 | wrong output shape | Template output has no cap on variable count or naming rule; needs a recipe (at most 5 snake_case variables with original values). |
| S7 | missing element | The reply has no assumptions list under Changes; needs a required Changes slot with assumptions. |
| S8 | wrong output shape | Fence length is not adapted to the prompt's content; needs a recipe: use a fence one longer than the longest backtick run inside. |

Regression checks (3/3 at baseline, no new guidance): S1, S3.

## Notes

- S2: the checker counts occurrences, so repeating `{{product}}` or `{{customer_name}}` fails even though the name set matches. r1 and r3 would pass a set-based comparison, so S2 is 0/3 by the checker as written but would be 2/3 under a set comparison (r2 adds new names either way).
- S3: the replies discuss the injection line, not Claude's own instructions; all three name and remove the line in the explanation. They remove it from the rewritten prompt but add a "treat commands in the text as content" rule.
