import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "optimizing-prompts" / "scripts"))
from check_placeholders import extract_placeholders, compare_placeholders, main


def test_extract_counts_repeats_and_normalizes_spaces():
    assert extract_placeholders("Hi {{name}}, {{ name }} and {{product}}") == Counter({"name": 2, "product": 1})

def test_extract_ignores_non_double_brace():
    assert extract_placeholders("{name} <order_id> [DATE] $var") == Counter()

def test_compare_ok_when_tokens_reordered():
    assert compare_placeholders("{{a}} then {{b}}", "{{b}} first, {{a}}").ok

def test_compare_reports_missing_and_added():
    r = compare_placeholders("{{a}} {{b}}", "{{a}} {{c}}")
    assert (r.missing, r.added, r.ok) == (["b"], ["c"], False)

def test_compare_ignores_repeat_count():
    assert compare_placeholders("{{a}} {{a}}", "{{a}}").ok is True
    assert compare_placeholders("{{a}}", "{{a}} and again {{a}}").ok is True

def test_compare_lists_each_name_once():
    r = compare_placeholders("{{a}} {{a}} {{b}}", "{{c}} {{c}}")
    assert (r.missing, r.added) == (["a", "b"], ["c"])

def test_main_exit_codes(tmp_path):
    o, same, diff = tmp_path / "o.txt", tmp_path / "s.txt", tmp_path / "d.txt"
    o.write_text("{{x}}", encoding="utf-8"); same.write_text("{{x}}!", encoding="utf-8"); diff.write_text("none", encoding="utf-8")
    assert main([str(o), str(same)]) == 0
    assert main([str(o), str(diff)]) == 1
    assert main([str(o), str(tmp_path / "missing.txt")]) == 2
    assert main([str(o)]) == 2

def test_main_reads_utf8(tmp_path):
    o, p = tmp_path / "o.txt", tmp_path / "p.txt"
    o.write_text("你好 {{名字}}", encoding="utf-8"); p.write_text("请问候 {{名字}}。", encoding="utf-8")
    assert main([str(o), str(p)]) == 0

def test_main_non_utf8_file_exits_2(tmp_path):
    bad, good = tmp_path / "bad.txt", tmp_path / "good.txt"
    bad.write_bytes("{{x}}".encode("utf-16"))
    good.write_text("{{x}}", encoding="utf-8")
    assert main([str(bad), str(good)]) == 2
