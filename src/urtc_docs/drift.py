# =============================================================================
# URTC-DOCS - src/urtc_docs/drift.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Drift of the files that every repository of the ecosystem carries as the same copy.

A few small files are meant to be identical in every repository (the documentation-policy and README-parity
checks, the manifest version bumper, the dashboard notifier). Only the name of the repository inside the file may differ. When one copy is
edited, or one repository is left behind, the checks stop meaning the same thing in each place. This reads the
copies next to each other, takes the text most repositories share as the reference, and reports the repositories
that differ, with the first differing line.
"""
from __future__ import annotations

import difflib
import re
import subprocess
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from . import devtools_lock, family

# Relative to the root of each repository. The community templates under .github/ are written by the central
# synchronisation of the profile repository and are not compared here.
SHARED_FILES: tuple[str, ...] = (
    "tools/_doc_policy.py",
    "tools/_file_headers.py",
    "tools/_profile_paths.py",
    "tools/_readme_parity.py",
    "bump_manifest_version.py",
    ".github/actions/urtc-baseline/action.yml",
    "tools/_tracked_names.py",
    "tools/build_test.py",
    "tools/pretty_run.py",
    "tools/run_host_tests.py",
    "tools/_readme_svg.py",
    "tools/make_architecture.py",
    "tools/make_structure.py",
    "tools/status_lights.py",
    "tools/sync_manifests.py",
    "tools/universal_readme_check.py",
    "test.sh",
    "test.bat",
)

_PLACEHOLDER = "<REPO>"

# Files that carry no name of a repository: they are the same text, byte for byte, in every repository and in the other families. A word of the family in
# them ("URTC" in a list of families) is text, not the name of a repository, so it is not turned into the placeholder.
VERBATIM_FILES = frozenset({"bump_manifest_version.py", "tools/universal_readme_check.py", "tools/sync_manifests.py"})

# Shared files that only the set of URTC-DEVTOOLS carries: the template kept here (for the repositories of the other ecosystem) does not have them.
NOT_IN_TEMPLATE = frozenset({"tools/sync_manifests.py"})


@dataclass(frozen=True)
class Drift:
    file: str
    repository: str
    detail: str


_FAMILY_NAME = re.compile(r"(?<![A-Za-z0-9_-])URTC(?:-[A-Z0-9]+)*(?![A-Za-z0-9_])")


def normalize(text: str, relative: str | None = None) -> str:
    """The text with Windows line endings turned into newlines and every name of a repository of the family (a
    header says which repository the file sits in) made generic: the name is the one thing allowed to differ.
    A verbatim file (``VERBATIM_FILES``) keeps its words."""
    text = text.replace("\r\n", "\n")
    return text if relative in VERBATIM_FILES else _FAMILY_NAME.sub(_PLACEHOLDER, text)


def _first_difference(reference: str, other: str) -> str:
    for line in difflib.unified_diff(reference.splitlines(), other.splitlines(), "reference", "this", n=0, lineterm=""):
        if line.startswith(("---", "+++", "@@")):
            continue
        return line[:160]
    return "different"


def matches_template(repository: str, text: str, canonical: str, relative: str | None = None) -> bool:
    """True when a copy is the canonical text with the name of its repository where it says <REPO>, or differs from it only in the names that
    ``normalize`` makes generic. The first test is the one for a canonical file that also names another repository in its words
    (``tools/_file_headers.py`` names URTC-COMMON): making every name of the copy generic would take that one too."""
    return text.replace("\r\n", "\n") == canonical.replace(_PLACEHOLDER, repository) or normalize(text, relative) == canonical


def compare(copies: dict[str, str], reference_text: str | None = None, relative: str | None = None) -> list[Drift]:
    """``copies`` maps a repository name to the text of one shared file. Returns the repositories that differ from
    the text most of them share (a tie is settled in favour of the text that sorts first by repository name)."""
    normalized = {name: normalize(text, relative) for name, text in copies.items()}
    if reference_text is not None:
        return [Drift("", name, f"differs from the template: {_first_difference(reference_text, normalized[name])}")
                for name, text in sorted(copies.items()) if not matches_template(name, text, reference_text, relative)]
    if len(normalized) < 2:
        return []
    counts = Counter(normalized.values())
    best = max(counts.values())
    first_of: dict[str, str] = {}
    for name in sorted(normalized):
        first_of.setdefault(normalized[name], name)
    reference = min((text for text, count in counts.items() if count == best), key=lambda text: first_of[text])
    reference_name = first_of[reference]
    return [Drift("", name, f"differs from {reference_name}: {_first_difference(reference, text)}")
            for name, text in sorted(normalized.items()) if text != reference]


def check_workspace(workspace: Path, files: tuple[str, ...] = SHARED_FILES, template_dir: Path | None = None) -> tuple[list[Drift], int]:
    """Returns the drift found and how many repositories were compared. With a template the copies are compared with it, without one with each other."""
    repos = family.discover(workspace)
    found: list[Drift] = []
    for relative in files:
        copies = {}
        for repo in repos:
            path = repo / relative
            if path.is_file():
                copies[repo.name] = path.read_text(encoding="utf-8", errors="replace")
        found += [Drift(relative, d.repository, d.detail) for d in compare(copies, template_text(relative, template_dir) if template_dir else None, relative)]
    return found, len(repos)


# ---------------------------------------------------------------------------------------------------------------
# The template: one canonical copy of each shared file, written once here and put into every repository.
# ---------------------------------------------------------------------------------------------------------------
TEMPLATE_NAME = "eh3d-repo-template"
TEMPLATE_DIR = Path(__file__).resolve().parents[2] / "template" / TEMPLATE_NAME


def source_dir(workspace: Path) -> Path:
    """Where the canonical files come from: ``files/`` of URTC-DEVTOOLS when that repository is next to the others (it is the source of the set),
    otherwise the template kept here, which only stays so that this repository can check itself alone (for example in CI)."""
    devtools = workspace / "URTC-DEVTOOLS" / "files"
    return devtools if devtools.is_dir() else TEMPLATE_DIR


def template_text(relative: str, template_dir: Path | None = None) -> str | None:
    """The canonical text of a shared file (the name of the repository written as <REPO>), or None when the template has none."""
    path = (template_dir or TEMPLATE_DIR) / relative
    return path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.is_file() else None


def render_for(repository: str, canonical: str, newline: str = "\n", existing: str | None = None) -> str:
    """The canonical text for one repository: its own name where the template says <REPO>.

    When the copy already there names the family in the same places (the same number of names as the template has placeholders), those names are kept in order: a
    trigger of a workflow that is called "URTC CI baseline" has to go on saying so, and the file of the repository called URTC would otherwise be written with the name of the folder."""
    if existing is not None:
        kept = _FAMILY_NAME.findall(existing.replace("\r\n", "\n"))
        if kept and len(kept) == canonical.count(_PLACEHOLDER):
            parts = canonical.split(_PLACEHOLDER)
            text = parts[0] + "".join(name + part for name, part in zip(kept, parts[1:], strict=True))
            return text.replace("\n", newline)
    return canonical.replace(_PLACEHOLDER, repository).replace("\n", newline)


def make_canonical(text: str) -> str:
    """The canonical form of a copy: line endings as newlines and the name of the repository as <REPO>."""
    return normalize(text)


@dataclass(frozen=True)
class SyncItem:
    repository: str
    file: str
    path: Path
    new_text: str
    newline: str


def plan_sync(workspace: Path, files: tuple[str, ...] = SHARED_FILES, template_dir: Path | None = None) -> list[SyncItem]:
    """Every copy that differs from the template, with the text it should have (the line endings of the copy are kept)."""
    items: list[SyncItem] = []
    for relative in files:
        canonical = template_text(relative, template_dir)
        if canonical is None:
            continue
        for repo in family.discover(workspace):
            path = repo / relative
            if not path.is_file():
                continue
            raw = path.read_bytes().decode("utf-8", errors="replace")
            newline = "\r\n" if "\r\n" in raw else "\n"
            if not matches_template(repo.name, raw, canonical, relative):
                items.append(SyncItem(repo.name, relative, path, render_for(repo.name, canonical, newline, None if relative in VERBATIM_FILES else raw), newline))
    return items


def unsaved(items: list[SyncItem]) -> list[SyncItem]:
    """The items whose file holds changes that are not committed (or is there and not tracked): writing them would lose that work."""
    found = []
    for item in items:
        root = next((folder for folder in item.path.parents if (folder / ".git").exists()), None)
        if root is None or not item.path.exists():
            continue
        status = subprocess.run(["git", "-C", str(root), "status", "--porcelain", "--", str(item.path)], capture_output=True, text=True)
        if status.returncode != 0 or status.stdout.strip():
            found.append(item)
    return found


def apply_sync(items: list[SyncItem]) -> None:
    for item in items:
        item.path.write_bytes(item.new_text.encode("utf-8"))


def plan_locks(workspace: Path, items: list[SyncItem], files: tuple[str, ...] = SHARED_FILES) -> list[SyncItem]:
    """The lock file (``tools/devtools.lock.json``) each repository should have once ``items`` are written: the version of the set (the one of
    URTC-DEVTOOLS next to the repositories) and the hash of every shared file it carries. Nothing is planned when URTC-DEVTOOLS is not there to name the version."""
    version = devtools_lock.set_version(workspace)
    if version is None:
        return []
    planned: list[SyncItem] = []
    for repo in family.discover(workspace):
        overrides = {item.file: item.new_text for item in items if item.repository == repo.name}
        hashes = devtools_lock.hashes_of(repo, files, overrides)
        if not hashes:
            continue
        path = repo / devtools_lock.LOCK_FILE
        current = path.read_bytes().decode("utf-8", errors="replace") if path.is_file() else None
        newline = "\r\n" if current is not None and "\r\n" in current else "\n"
        wanted = devtools_lock.render(version, hashes)
        if current is None or current.replace("\r\n", "\n") != wanted:
            planned.append(SyncItem(repo.name, devtools_lock.LOCK_FILE, path, wanted.replace("\n", newline), newline))
    return planned
