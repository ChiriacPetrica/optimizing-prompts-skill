import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
PWSH = shutil.which("pwsh")


@pytest.mark.skipif(PWSH is None, reason="pwsh is not installed")
def test_install_copies_skill_without_bytecode(tmp_path):
    stray = ROOT / "optimizing-prompts" / "scripts" / "__pycache__"
    created = not stray.exists()
    stray.mkdir(exist_ok=True)
    junk = stray / "junk.pyc"
    junk.write_bytes(b"")
    target = tmp_path / "skills" / "optimizing-prompts"
    try:
        subprocess.run([PWSH, "-NoProfile", "-File", str(ROOT / "scripts" / "install.ps1"), "-Target", str(target)],
                       check=True, capture_output=True)
    finally:
        junk.unlink()
        if created:
            stray.rmdir()
    assert (target / "SKILL.md").is_file()
    assert (target / "scripts" / "check_placeholders.py").is_file()
    assert not list(target.rglob("__pycache__")), "bytecode was copied into the installed skill"
