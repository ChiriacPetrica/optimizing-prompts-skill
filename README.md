# optimizing-prompts

A Claude skill that turns Claude into a prompt optimizer. You paste a prompt. Claude rewrites it, refines it on request, evaluates or compares versions, and extracts reusable variables. No app and no API keys are needed.

## Modes

| Mode | What the skill does |
|---|---|
| System prompt | Rewrites into a role skeleton: Role, Profile, Skills, Rules, Workflow, (OutputFormat), Initialization. Three styles: general, output-format, analytical. |
| User prompt | Improves clarity, specificity, structure and effectiveness (basic); makes abstract terms concrete and measurable (professional); turns a goal into a step-by-step plan prompt (planning). |
| Iterate | Folds a change request into an existing prompt. Never carries out the request itself. |
| Evaluate | Scores a prompt on 5 design dimensions, or a prompt-plus-output on 4 result dimensions. Gives 0-3 improvements and 0-3 exact-match patches. |
| Compare | Scores two versions side by side and picks one. If the agent can run sub-agents, it first runs both versions on the same sample input. |
| Variables | Proposes at most 5 `{{snake_case}}` variables, each anchored to text that appears exactly in the prompt. |
| Image prompt | Natural-language visual description built on 7 anchors: subject, action, environment, composition/viewpoint, lighting/time, color/material, atmosphere. |

In every mode the skill treats the prompt as material to edit, keeps placeholders (`{{x}}`, `{x}`, `<x>`, `[X]`, `$x`) and hard constraints verbatim, keeps the prompt's language, and states its assumptions.

## Install

```powershell
pwsh -File scripts/install.ps1
```

This copies `optimizing-prompts/` to `$HOME\.claude\skills\optimizing-prompts`, replacing any earlier copy.

## Tests

```
python -m pytest tests
```

These cover the placeholder checker (`optimizing-prompts/scripts/check_placeholders.py`) and the skill's file structure. Eval scenarios and results are in `evals/`.

## Attribution

Techniques adapted from linshenkx/prompt-optimizer (AGPL-3.0); no template text is copied.

## License

TBD.
