# =============================================================================
# URTC-DOCS - tests/test_cli_edges.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Edges of the command line that the other tests do not reach: the writing and the checking of the generated brand files and READMEs in a throw-away
folder, the long list of findings of the publication check, the refusal to rewrite the signing table without URTC and the single-repository filter of the
claims check. Nothing is written outside the temporary folders."""
from __future__ import annotations

from pathlib import Path

from conftest import write_repo

from urtc_docs import cli, publication, readmes


def test_make_brand_writes_then_passes_then_fails_when_a_file_changes(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cli, "REPO", tmp_path)
    assert cli.make_brand(["--check"]) == 1
    assert "BRAND=FAIL out of date" in capsys.readouterr().err
    assert not (tmp_path / "images").exists()
    assert cli.make_brand([]) == 0
    assert "BRAND=WRITTEN 2 files" in capsys.readouterr().out
    assert (tmp_path / "images" / "URTC_ECOSYSTEM.svg").is_file()
    assert cli.make_brand(["--check"]) == 0
    (tmp_path / "brand" / "URTC_DOCS_ICON.svg").write_text("changed", encoding="utf-8")
    assert cli.make_brand(["--check"]) == 1
    err = capsys.readouterr().err
    assert "URTC_DOCS_ICON.svg" in err and "URTC_ECOSYSTEM.svg" not in err


def test_make_readmes_writes_checks_and_accepts_windows_line_endings(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cli, "REPO", tmp_path)
    monkeypatch.setattr(readmes, "outputs", lambda repo: {"README.md": "one\ntwo\n", "README_spa.md": "uno\n"})
    assert cli.make_readmes(["--check"]) == 1
    assert "README.md" in capsys.readouterr().err
    assert cli.make_readmes([]) == 0
    assert (tmp_path / "README_spa.md").read_text(encoding="utf-8") == "uno\n"
    assert cli.make_readmes(["--check"]) == 0
    (tmp_path / "README.md").write_bytes(b"one\r\ntwo\r\n")
    assert cli.make_readmes(["--check"]) == 0
    (tmp_path / "README_spa.md").write_text("otro\n", encoding="utf-8")
    assert cli.make_readmes(["--check"]) == 1
    err = capsys.readouterr().err
    assert "README_spa.md" in err and "README.md," not in err


def test_the_publication_check_lists_forty_findings_and_counts_the_rest(tmp_path, monkeypatch, capsys):
    write_repo(tmp_path, "URTC-ONE")
    findings = [("BLOCK", "n", f"file{i}", "what") for i in range(45)]
    monkeypatch.setattr(publication, "check_repo", lambda repo, history=False, ref=None: findings)
    monkeypatch.setattr(publication, "summarize", lambda items: (len(items), 0))
    assert cli.publication_check(["--workspace", str(tmp_path), "URTC-ONE"]) == 1
    out = capsys.readouterr().out
    assert "file39" in out and "file40" not in out
    assert "... and 5 more" in out
    assert "PUBLICATION_CHECK=FAIL" in out


def test_the_publication_check_passes_when_nothing_blocks(tmp_path, monkeypatch, capsys):
    write_repo(tmp_path, "URTC-ONE")
    monkeypatch.setattr(publication, "check_repo", lambda repo, history=False, ref=None: [("REVIEW", "n", "f", "w")])
    monkeypatch.setattr(publication, "summarize", lambda items: (0, len(items)))
    assert cli.publication_check(["--workspace", str(tmp_path), "URTC-ONE"]) == 0
    assert "PUBLICATION_CHECK=PASS" in capsys.readouterr().out


def test_the_signing_table_is_not_rewritten_without_urtc_next_to_the_hub(tmp_path, capsys):
    repo = write_repo(tmp_path, "URTC-ONE")
    (repo / "README.md").write_text("# One\n", encoding="utf-8")
    before = {p.name for p in Path(cli.REPO, "data").iterdir()}
    assert cli.check_claims(["--workspace", str(tmp_path), "--update-signing"]) == 1
    assert "SIGNING=FAIL URTC is not next to this repository" in capsys.readouterr().err
    assert {p.name for p in Path(cli.REPO, "data").iterdir()} == before


def test_the_claims_check_with_an_unknown_repository_filter_is_a_skip_or_a_failure(tmp_path, capsys):
    repo = write_repo(tmp_path, "URTC-ONE")
    (repo / "README.md").write_text("# One\n", encoding="utf-8")
    assert cli.check_claims(["--workspace", str(tmp_path), "--repo", "URTC-OTHER"]) == 0
    assert "CLAIMS=SKIP" in capsys.readouterr().out
    assert cli.check_claims(["--workspace", str(tmp_path), "--repo", "URTC-OTHER", "--require-siblings"]) == 1
    assert "CLAIMS=FAIL" in capsys.readouterr().err


def test_an_unknown_command_is_refused_with_the_list_of_commands(capsys):
    assert cli.main(["nonsense"]) == 2
    assert "unknown command 'nonsense'" in capsys.readouterr().err
    assert cli.main(["help"]) == 0
