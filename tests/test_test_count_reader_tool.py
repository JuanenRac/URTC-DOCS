# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
"""The reader of the test counts: it writes the exact numbers into glance.json and refuses a README that states another number."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("test_count_reader", ROOT / "tools" / "test_count_reader.py")
reader = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(reader)


def write_repo(workspace: Path, name: str, number: int, tests: int) -> None:
    repo = workspace / name
    (repo / "tests").mkdir(parents=True)
    (repo / "tests" / "test_a.py").write_text("".join(f"def test_{i}():\n    assert True\n\n" for i in range(tests)), encoding="utf-8")
    for readme in reader.README_NAMES:
        (repo / readme).write_text(f"![Tests](https://img.shields.io/badge/Tests-{number}-2ea44f.svg)\n\n| Tests | {number} |\n", encoding="utf-8")


def test_measure_apply_and_check(tmp_path):
    workspace = tmp_path / "ws"
    workspace.mkdir()
    write_repo(workspace, "R", 9, 3)
    glance = tmp_path / "glance.json"
    glance.write_text(json.dumps({"repos": {"R": {"tests": {"count": 9, "command": "python -m pytest -q"}}}}), encoding="utf-8")
    report = tmp_path / "test-counts.json"
    assert reader.main(["measure", "--workspace", str(workspace), "--repo", "R", "--glance", str(glance), "--out", str(report)]) == 0
    assert json.loads(report.read_text(encoding="utf-8"))["repos"]["R"]["count"] == 3
    assert reader.main(["check", str(report), "--workspace", str(workspace)]) == 1
    assert reader.main(["apply-glance", str(report), str(glance)]) == 0
    assert json.loads(glance.read_text(encoding="utf-8"))["repos"]["R"]["tests"]["count"] == 3


def test_the_firmware_assertions_are_the_call_sites_of_the_host_tests(tmp_path):
    repo = tmp_path / "FW"
    (repo / "tests").mkdir(parents=True)
    (repo / "tests" / "test_x.c").write_text("TEST_ASSERT(a, 'm');\nTEST_ASSERT(b, 'n');\n", encoding="utf-8")
    assert reader.measure_repo(repo, {"kinds": ["chost"]}, False)["count"] == 2


def test_the_count_workflow_measures_applies_and_checks():
    workflow = (ROOT / ".github" / "workflows" / "count-tests.yml").read_text(encoding="utf-8")
    for needle in ("test_count_reader.py measure", "test_count_reader.py apply-glance", "test_count_reader.py check", "name: test-counts"):
        assert needle in workflow
    assert "secrets." not in workflow
