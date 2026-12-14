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

This copies `optimizing-prompts/` to `$HOME\.claude\skills\optimizing-prompts`, replacing any earlier copy. Pass `-Target <folder>` to install somewhere else, such as a project's `.claude\skills\optimizing-prompts`.

On macOS or Linux:

```sh
mkdir -p ~/.claude/skills && rm -rf ~/.claude/skills/optimizing-prompts && cp -R optimizing-prompts ~/.claude/skills/ && find ~/.claude/skills/optimizing-prompts -name __pycache__ -prune -exec rm -rf {} +
```

## When it activates

Claude Code loads the skill in every new session and uses it when your request matches its description: optimizing, improving, rewriting, refining, iterating on, evaluating, scoring or comparing an LLM prompt or system prompt; extracting reusable `{{variables}}`; or sharpening a text-to-image prompt. For example:

- "Optimize this system prompt: …"
- "Here's my prompt. Add a rule that it must answer in JSON."
- "Which of these two prompts is better?"
- "Turn this into a reusable template."

It stays out of requests that only contain a prompt you want answered, and out of code or query optimization. To call it directly, type `/optimizing-prompts` or name it in your message.

## Tests

Needs Python 3.10+ and pytest (`python -m pip install pytest`). The installer test runs only where `pwsh` is installed.

```
python -m pytest tests
```

These cover the placeholder checker (`optimizing-prompts/scripts/check_placeholders.py`) and the skill's file structure. Eval scenarios and results are in `evals/`.

## Attribution

Techniques adapted from linshenkx/prompt-optimizer (AGPL-3.0); no template text is copied.

## License

[MIT](LICENSE)
