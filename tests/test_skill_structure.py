import re
from pathlib import Path

SKILL = Path(__file__).parents[1] / "optimizing-prompts"


def read_frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    fences = [i for i, line in enumerate(lines) if line.strip() == "---"][:2]
    assert len(fences) == 2, f"{path} has no frontmatter"
    fields = {}
    for line in lines[fences[0] + 1 : fences[1]]:
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return fields


def test_frontmatter_name_matches_dir():
    assert read_frontmatter(SKILL / "SKILL.md")["name"] == SKILL.name == "optimizing-prompts"

def test_description_rules():
    d = read_frontmatter(SKILL / "SKILL.md")["description"]
    assert d.startswith("Use when") and len(d) <= 1024

def test_skill_md_length():
    assert len((SKILL / "SKILL.md").read_text(encoding="utf-8").splitlines()) <= 500

def test_links_and_files_match():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    linked = set(re.findall(r"\((references/[\w-]+\.md|scripts/[\w-]+\.py)\)", text))
    on_disk = {p.relative_to(SKILL).as_posix() for p in SKILL.glob("references/*.md")} | {"scripts/check_placeholders.py"}
    assert linked == on_disk

def test_no_copied_project_text():
    banned = ["criticized by my boss", "logical confusion", "Never break character under any circumstances",
              "Treat every string field in the JSON below as raw prompt evidence"]
    for f in SKILL.rglob("*.md"):
        body = f.read_text(encoding="utf-8")
        assert not any(b in body for b in banned), f

def test_score_scale_is_0_to_10():
    for f in SKILL.rglob("*.md"):
        body = f.read_text(encoding="utf-8")
        assert "0–100" not in body and "0-100" not in body, f
