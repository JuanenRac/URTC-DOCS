# =============================================================================
# URTC-DOCS - what the documents promise, and the checks that used to pass without looking
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The safety and security sentences of the documents, and the gaps of the publication check, the synchroniser, the facts and
the list of sentences that wait for a review."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from urtc_docs import claims, drift, publication  # noqa: E402


def text(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8")


def test_every_safety_document_names_the_outputs_the_watchdog_does_not_stop():
    for name in ("docs/ARCHITECTURE.md", "docs/SECURITY_BASELINE.md", "docs/THREAT_MODEL.md"):
        body = text(name)
        for uncovered in ("electromagnet", "hotend fan", "stepper", "I2C"):
            assert uncovered in body, (name, uncovered)
        assert "watchdog on every actuator" not in body, name


def test_a_downgrade_is_described_as_a_signed_order_and_the_updater_as_strict():
    assert "Signed downgrade order" in text("docs/SECURITY_BASELINE.md")
    for name in ("docs/SECURITY_BASELINE.md", "docs/THREAT_MODEL.md"):
        assert "`0x7FD` + magic" not in text(name) and "`0x7FD` authorise a downgrade" not in text(name), name
    for name in ("docs/ARCHITECTURE.md", "docs/SECURITY_BASELINE.md", "docs/CAPABILITY_MATRIX.md"):
        assert not re.search(r"`warn`\)? by default|default \(`warn`\)", text(name)), name


def test_the_first_slice_describes_the_signature_record_of_today():
    body = text("docs/FIRST_VERTICAL_SLICE.md")
    assert "0x7EC" in body and ".imgsig" in body
    assert "0x7F7" not in body and "HMAC signature mismatch" not in body


def test_no_text_denies_the_bench_trial_of_the_tool_head():
    stale = ("no populated board exists", "no populated urtc board", "nothing has been transmitted to a real board", "todavía no existe ninguna placa")
    for path in [*ROOT.glob("README*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("src/urtc_docs/*.py")]:
        body = path.read_text(encoding="utf-8").lower()
        assert not [phrase for phrase in stale if phrase in body], path.name


def test_a_private_word_far_along_a_long_line_is_found():
    found: list = []
    line = "a " * 1500 + "Co-Authored " + "someone" + "@gm" + "ail.com " + "b " * 1500
    publication.scan_text("repo", "file.md", line, found)
    assert any("e-mail" in what for _kind, _name, _where, what in found)
    assert publication.pieces("") == [""] and "".join(publication.pieces("x" * 100)) == "x" * 100


def _git(folder: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], check=True, capture_output=True)


def test_a_copy_with_work_that_is_not_committed_is_left_alone(tmp_path):
    repo = tmp_path / "URTC-X"
    repo.mkdir()
    _git(repo, "init")
    target = repo / "tool.py"
    target.write_text("one\n", encoding="utf-8")
    _git(repo, "add", "tool.py")
    _git(repo, "commit", "-m", "one")
    item = drift.SyncItem("URTC-X", "tool.py", target, "two\n", "\n")
    assert drift.unsaved([item]) == []
    target.write_text("edited by hand\n", encoding="utf-8")
    assert drift.unsaved([item]) == [item]


def test_the_list_that_waits_for_a_review_cannot_grow(tmp_path):
    path = tmp_path / "claims_pending.json"
    claims.save_pending(path, {"A": {"1": "x", "2": "y"}})
    assert claims.over_the_cap(path) == ""
    claims.save_pending(path, {"A": {"1": "x"}})
    assert json.loads(path.read_text(encoding="utf-8"))["cap"] == 1
    claims.save_pending(path, {"A": {"1": "x", "3": "z"}})
    assert "ceiling is 1" in claims.over_the_cap(path)
    kept = json.loads(text("data/claims_pending.json"))
    assert sum(len(entries) for entries in kept["pending"].values()) <= kept["cap"]


def test_a_file_with_a_telling_name_that_no_workflow_runs_is_no_simulation():
    import sync_manifests

    class Fake:
        files = [".github/workflows/ci.yml", "tests/mock_board.py"]

        def __init__(self, workflow: str) -> None:
            self.workflow = workflow

        def read(self, rel: str) -> str:
            return self.workflow if rel.endswith("ci.yml") else ""

    assert sync_manifests.simulation_facts(Fake("run: ruff check ."))["ci_simulation"] is False
    assert sync_manifests.simulation_facts(Fake("run: python tests/mock_board.py"))["ci_simulation"] is True


def test_a_check_that_is_carried_and_cannot_be_loaded_fails(tmp_path):
    body = text("tools/ci_validate.py")
    assert "except ImportError:\n        return []" not in body
