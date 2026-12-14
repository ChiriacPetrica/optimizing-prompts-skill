"""Check that {{placeholder}} names survive prompt optimization unchanged.

Names are compared after stripping inner whitespace, `{{{a}}}` counts as `a`,
and `{{ }}` counts as an empty name.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from dataclasses import dataclass

PLACEHOLDER_RE = re.compile(r"\{\{\s*([^{}]+?)\s*\}\}")


def extract_placeholders(text: str) -> Counter[str]:
    return Counter(match.strip() for match in PLACEHOLDER_RE.findall(text))


@dataclass(frozen=True)
class PlaceholderReport:
    missing: list[str]
    added: list[str]

    @property
    def ok(self) -> bool:
        return not self.missing and not self.added


def compare_placeholders(original: str, optimized: str) -> PlaceholderReport:
    before = set(extract_placeholders(original))
    after = set(extract_placeholders(optimized))
    return PlaceholderReport(
        missing=sorted(before - after),
        added=sorted(after - before),
    )


def _read(path: str) -> str:
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def _use_utf8_output() -> None:
    # Pipes on Windows default to a legacy code page (cp1252) that cannot print
    # most non-Latin placeholder names; UTF-8 is what agent shells read.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")


def main(argv: list[str] | None = None) -> int:
    _use_utf8_output()
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("usage: check_placeholders.py ORIGINAL OPTIMIZED", file=sys.stderr)
        return 2
    try:
        original = _read(args[0])
        optimized = _read(args[1])
    except (OSError, UnicodeDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    report = compare_placeholders(original, optimized)
    if report.ok:
        print("OK")
        return 0
    for name in report.missing:
        print(f"MISSING: {name}")
    for name in report.added:
        print(f"ADDED: {name}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
