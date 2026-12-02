#!/usr/bin/env python3
# =============================================================================
# URTC-DOCS - tools/test_count_reader.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""test_count_reader.py - ONE reader of the real number of tests of a repository family.

Three modes (stdlib only, no third-party imports):

  measure  count the tests of every repository next to each other in a workspace and write a JSON report.
           Exact counts need the runner of each suite (pytest --collect-only, vitest/jest, ctest -N,
           cargo test -- --list, go test -list, Gradle/JUnit XML, flutter test); the ones that COMPILE only run
           under GitHub Actions (GITHUB_ACTIONS=true). On a plain PC they fall back to a scan of the source,
           reported as method "approx", which is never trusted by `check`.
  from-glance  make a report from the counts that a glance.json records (the ecosystems that already measure in Actions).
  apply-glance  write the exact counts of a report into the tests.count of a glance.json (URTC-DOCS).
  read     print the counts of a report: from a file, or the artifact `test-counts` of the latest successful run of
           a workflow (`--artifact OWNER/REPO[:WORKFLOW]`, uses `gh run download`, nothing is measured here).
  check    compare a report with what the documents say: the Tests badge and the Tests row of every README
           (en, es, de, fr, it, ja, zh, pt) and the test counts written in the project manifests. Exit 1 on any
           difference of an exactly measured repository.

Report format (schema 1):
  {"schema": 1, "measured_in": "actions"|"local", "repos": {"NAME": {"count": 12, "method": "exact", "kinds": {"python": 12}, "exact_kinds": ["python"], "static": {"python": 12}}}}

Examples:
  py -3 test_count_reader.py measure --workspace .. --out test-counts.json            (in Actions)
  py -3 test_count_reader.py read test-counts.json --repo HYDRA-UMC-OS
  py -3 test_count_reader.py read --artifact JuanenRac/HYDRA-UMC-DOCS:count-tests.yml --out data/test_counts.json
  py -3 test_count_reader.py check test-counts.json --workspace ..            (exit 1 when a README or manifest differs)

--glance FILE takes the suites from the tests.command of a data/glance.json (HYDRA-UMC and URTC documentation hubs).
Optional --spec FILE: {"REPO": {"kinds": ["pytest"], "pytest_dir": "tests", "extra_unittest": [["src/x/tests", "test_*.py"]]}}
overrides the autodetection of one repository (the count of a document that adds several suites).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Callable

NO_WINDOW = 0x08000000 if os.name == "nt" else 0
SKIP_DIRS = {".git", "node_modules", "target", "build", "dist", "__pycache__", ".venv", "venv", ".gradle", ".dart_tool", ".pytest_cache"}
IN_ACTIONS = os.environ.get("GITHUB_ACTIONS") == "true"
README_NAMES = ["README.md"] + [f"README_{code}.md" for code in ("deu", "fra", "ita", "jpn", "por", "spa", "zho")]
# first cell of the Tests row in the glance table of every language, and the alt of the badge
TESTS_WORDS = ("Tests", "Test", "Pruebas", "Testes", "テスト", "测试", "測試", "Tests automatiques", "Prüfungen")
BADGE = re.compile(r"img\.shields\.io/badge/(?:Tests|Test|Pruebas|Testes|テスト|%E3%83%86%E3%82%B9%E3%83%88|测试|%E6%B5%8B%E8%AF%95)-(\d+)")
ROW = re.compile(r"(?m)^\|\s*(?:" + "|".join(re.escape(w) for w in TESTS_WORDS) + r")\s*\|\s*(\d+)\b")


def run(argv, cwd: Path, env=None, timeout: int = 3600) -> subprocess.CompletedProcess | None:
    try:
        return subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout, creationflags=NO_WINDOW)
    except (OSError, subprocess.TimeoutExpired):
        return None


def walk(base: Path, suffixes: tuple[str, ...]):
    for path in base.rglob("*"):
        if path.is_file() and path.suffix in suffixes and not (set(path.relative_to(base).parts) & SKIP_DIRS):
            yield path


def text_of(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


# ---------------------------------------------------------------- counters (each returns (count, method) or None)

def python_env(repo: Path) -> dict[str, str]:
    paths = [repo / "src", repo, repo / "agent", repo / "agent" / "src"]
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    env["PYTHONPATH"] = os.pathsep.join([str(p) for p in paths if p.is_dir()] + ([env["PYTHONPATH"]] if env.get("PYTHONPATH") else []))
    return env


def count_pytest_many(repo: Path, targets: list[str]) -> int | None:
    done = run([sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider", *targets], repo, python_env(repo))
    if done is None or done.returncode not in (0, 5):
        return None
    summary = re.search(r"(\d+)(?:/\d+)? tests? collected", done.stdout)
    if summary:
        return int(summary.group(1))
    lines = [line for line in done.stdout.splitlines() if "::" in line and not line.startswith((" ", "="))]
    return len(lines) or None


UNITTEST_SNIPPET = """
import sys, unittest
sys.path.insert(0, '.')
suite = unittest.TestLoader().discover(sys.argv[1], pattern=sys.argv[2])
def flat(node):
    for item in node:
        if isinstance(item, unittest.TestSuite):
            yield from flat(item)
        else:
            yield item
found = list(flat(suite))
print('COUNT=%d FAILED=%d' % (len(found), sum(type(t).__name__ == '_FailedTest' for t in found)))
"""


def count_unittest(repo: Path, start: str = "tests", pattern: str = "test*.py") -> int | None:
    done = run([sys.executable, "-c", UNITTEST_SNIPPET, start, pattern], repo, python_env(repo))
    match = re.search(r"COUNT=(\d+) FAILED=(\d+)", done.stdout) if done else None
    return int(match.group(1)) if match and not int(match.group(2)) else None


def python_targets(repo: Path, spec: dict) -> list[str]:
    """The folders that hold the Python tests: the spec's, or every folder with test_*.py / *_test.py files that is not inside another one."""
    if spec.get("pytest_dir"):
        return [spec["pytest_dir"]] if (repo / spec["pytest_dir"]).exists() else []
    folders = {path.parent for path in walk(repo, (".py",)) if path.name.startswith("test_") or path.name.endswith("_test.py")}
    top = [f for f in folders if not any(other != f and other in f.parents for other in folders)]
    return sorted(str(f.relative_to(repo).as_posix()) or "." for f in top)


def count_python(repo: Path, spec: dict) -> int | None:
    targets = python_targets(repo, spec)
    if not targets:
        return None
    probe = run([sys.executable, "-c", "import pytest"], repo)
    total = None
    if spec.get("runner") == "unittest" and len(targets) == 1:   # the documented command is unittest: its discovery is the number
        total = count_unittest(repo, targets[0], spec.get("pattern", "test*.py"))
    elif probe and probe.returncode == 0:
        total = count_pytest_many(repo, targets)
    if total is None and len(targets) == 1:
        total = count_unittest(repo, targets[0], spec.get("pattern", "test*.py"))
    if total is None:
        return None
    for start, pattern in spec.get("extra_unittest", []):
        more = count_unittest(repo, start, pattern)
        if more is None:
            return None
        total += more
    return total


def static_count(repo: Path, kind: str) -> int | None:
    total = 0
    if kind == "python":
        for path in walk(repo, (".py",)):
            if path.name.startswith("test_") or path.name.endswith("_test.py"):
                total += len(re.findall(r"(?m)^\s*(?:async )?def test_", text_of(path)))
    elif kind == "go":
        for path in walk(repo, (".go",)):
            if path.name.endswith("_test.go"):
                total += len(re.findall(r"(?m)^func (?!TestMain\()(?:Test|Fuzz)\w*\(", text_of(path)))
    elif kind == "cargo":
        for path in walk(repo, (".rs",)):
            total += len(re.findall(r"#\[(?:tokio::)?test(?:\([^)]*\))?\]", text_of(path)))
    elif kind == "js":
        for path in walk(repo, (".ts", ".tsx", ".js", ".mjs", ".cjs")):
            if re.search(r"\.(test|spec)\.\w+$", path.name) or {"tests", "test", "__tests__"} & set(path.relative_to(repo).parts):
                total += len(re.findall(r"(?m)^\s*(?:it|test)(?:\.(?:only|each))?\s*\(", text_of(path)))
    elif kind == "dart":
        for path in walk(repo, (".dart",)):
            if path.name.endswith("_test.dart"):
                total += len(re.findall(r"(?m)^\s*(?:test|testWidgets)\s*\(", text_of(path)))
    elif kind == "kotlin":
        for path in walk(repo, (".kt", ".java")):
            if "test" in path.relative_to(repo).parts or "src/test" in path.as_posix():
                total += len(re.findall(r"@Test\b", text_of(path)))
    elif kind == "swift":
        for path in walk(repo, (".swift",)):
            if "Tests" in path.relative_to(repo).parts:
                total += len(re.findall(r"(?m)^\s*func test\w*\(", text_of(path)))
    elif kind == "ctest":
        cmake = repo / "tests" / "CMakeLists.txt"
        if cmake.is_file():
            total = len(set(re.findall(r"(?m)^\s*add_test\(\s*NAME\s+(\S+)", text_of(cmake))))
    elif kind == "chost":   # the TEST_ASSERT( call sites of tests/test_*.c: what the firmware READMEs call "checks"
        for path in (repo / "tests").glob("test_*.c") if (repo / "tests").is_dir() else []:
            total += len(re.findall(r"TEST_ASSERT\(", text_of(path)))
    return total or None


def native_go(repo: Path) -> int | None:
    module = repo if (repo / "go.mod").is_file() else next((p.parent for p in sorted(repo.rglob("go.mod")) if "node_modules" not in p.parts), repo)
    done = run(["go", "test", "-list", ".", "./..."], module)
    return len(re.findall(r"(?m)^(?:Test|Fuzz)\w*\s*$", done.stdout)) or None if done and done.returncode == 0 else None


def native_cargo(repo: Path) -> int | None:
    done = run(["cargo", "test", "--quiet", "--", "--list"], repo)
    return len(re.findall(r"(?m)^\S.*: test\s*$", done.stdout)) or None if done and done.returncode == 0 else None


def native_js(repo: Path) -> int | None:
    if not (repo / "node_modules").is_dir():
        return None
    package = text_of(repo / "package.json") if (repo / "package.json").is_file() else ""
    if "vitest" in package:
        with tempfile.TemporaryDirectory() as folder:
            report = Path(folder) / "report.json"
            done = run(["npx", "--no-install", "vitest", "run", "--reporter=json", f"--outputFile.json={report}"], repo)
            if not done or not report.is_file():
                return None
            data = json.loads(text_of(report))
        if data.get("success") is False or data.get("numFailedTests"):
            return None   # a failing run drops tests from the total: not trusted
        return int(data.get("numTotalTests") or 0) or None
    if re.search(r"\bjest\b", package):
        done = run(["npx", "--no-install", "jest", "--listTests", "--json"], repo)
        return None  # jest lists files, not tests: run it with --json instead
    if "--test" in package:
        done = run(["npm", "run", "test"], repo)
        match = re.search(r"(?m)^(?:#|ℹ)\s*tests\s+(\d+)", done.stdout) if done and done.returncode == 0 else None
        return int(match.group(1)) if match else None
    return None


def native_flutter(repo: Path) -> int | None:
    done = run(["flutter", "test", "--no-pub", "--reporter", "json"], repo)
    if not done or done.returncode != 0:
        return None
    total = 0
    for line in done.stdout.splitlines():
        if line.startswith("{"):
            try:
                event = json.loads(line)
            except ValueError:
                continue
            name = event.get("test", {}).get("name", "") if event.get("type") == "testStart" else None
            if name is not None and not name.startswith("loading ") and "(setUpAll)" not in name and "(tearDownAll)" not in name:
                total += 1
    return total or None


def native_gradle(repo: Path, task: str = "testDebugUnitTest") -> int | None:
    wrapper = "gradlew.bat" if os.name == "nt" else "./gradlew"
    if not (repo / wrapper.lstrip("./")).is_file():
        return None
    done = run([wrapper, "--console=plain", "clean" + task[0].upper() + task[1:], task], repo)
    if not done or done.returncode != 0:
        return None
    total = sum(int(m.group(1)) for r in repo.glob(f"**/build/test-results/{task}/*.xml") if (m := re.search(r'<testsuite [^>]*\btests="(\d+)"', text_of(r))))
    return total or None


def native_ctest(repo: Path) -> int | None:
    if not (repo / "tests" / "CMakeLists.txt").is_file():
        return None
    with tempfile.TemporaryDirectory() as folder:
        if not run(["cmake", "-S", "tests", "-B", folder], repo):
            return None
        done = run(["ctest", "-N", "--test-dir", folder], repo)
    match = re.search(r"Total Tests:\s*(\d+)", done.stdout) if done else None
    return int(match.group(1)) if match else None


# kind -> (marker file(s) deciding that the repo has the suite, native counter (compiles: Actions only))
def detect(repo: Path) -> dict[str, Callable[[Path], int | None] | None]:
    kinds: dict[str, Callable[[Path], int | None] | None] = {}
    if python_targets(repo, {}):
        kinds["python"] = None
    if (repo / "Cargo.toml").is_file():
        kinds["cargo"] = native_cargo
    if any(repo.rglob("go.mod")) and not any("node_modules" in p.parts for p in repo.rglob("go.mod")):
        kinds["go"] = native_go
    package = repo / "package.json"
    if package.is_file() and re.search(r"vitest|jest|--test", text_of(package)) and any(walk(repo, (".ts", ".tsx", ".js", ".mjs"))):
        kinds["js"] = native_js
    if (repo / "pubspec.yaml").is_file() and (repo / "test").is_dir():
        kinds["dart"] = native_flutter
    if (repo / "gradlew").is_file() and any(repo.rglob("src/test")):
        kinds["kotlin"] = native_gradle
    if (repo / "tests" / "CMakeLists.txt").is_file():
        kinds["ctest"] = native_ctest
    if static_count(repo, "chost"):
        kinds["chost"] = None   # counted from the source by definition (exact): the assertions are call sites, not runs
    return kinds


def measure_repo(repo: Path, spec: dict, allow_native: bool, only: set[str] | None = None) -> dict:
    kinds = detect(repo)
    partial: list[str] = []
    if only:
        partial = sorted(set(kinds) - only)   # suites that exist but were not asked for: the total is then not the number a README adds up
        kinds = {kind: native for kind, native in kinds.items() if kind in only}
    if spec.get("kinds"):
        kinds = {kind: kinds.get(kind) for kind in spec["kinds"]}
    parts: dict[str, int] = {}
    exact_kinds: list[str] = []
    for kind, native in kinds.items():
        is_exact = True
        if kind == "python":
            found = count_python(repo, spec)
            if found is None:
                found, is_exact = static_count(repo, "python"), False   # collection failed (a dependency is missing)
        elif kind == "chost":
            found = static_count(repo, kind)
        else:
            found = native(repo) if native and allow_native else None
            if found is None:
                found, is_exact = static_count(repo, kind), False
        if found:
            parts[kind] = found
            if is_exact:
                exact_kinds.append(kind)
    if not parts:
        return {"count": None, "method": "unmeasured", "kinds": {}}
    # "static": what a scan of the source says at the moment of the measure, so that a reader can follow later changes (measured + static now - static then)
    static = {kind: static_count(repo, kind) or 0 for kind in parts}
    return {"count": sum(parts.values()), "method": "exact" if len(exact_kinds) == len(parts) else "approx", "kinds": parts, "exact_kinds": exact_kinds, "static": static, **({"partial": partial} if partial else {})}


# ---------------------------------------------------------------- modes

def spec_from_glance(path: str) -> dict:
    """The suites that a glance.json entry documents (tests.command) as a spec: the number of the README counts exactly those."""
    spec: dict[str, dict] = {}
    for name, entry in json.loads(text_of(Path(path))).get("repos", {}).items():
        command = (entry.get("tests") or {}).get("command") or ""
        one: dict = {}
        if re.search(r"\bcargo\b", command):
            one["kinds"] = ["cargo"]
        elif re.search(r"\bgo test\b", command):
            one["kinds"] = ["go"]
        elif re.search(r"\bnpm\b", command):
            one["kinds"] = ["js"]
        elif re.search(r"\bflutter\b", command):
            one["kinds"] = ["dart"]
        elif "gradlew" in command:
            one["kinds"] = ["kotlin"]
        elif command:
            one["kinds"] = ["python"]
            folder = re.search(r"\b(agent/tests|tests)\b", command)
            start = re.search(r"-s (\S+)", command)
            explicit = folder.group(1) if folder else start.group(1) if start else None
            if explicit:   # a command that names no folder runs everything: the folders are found
                one["pytest_dir"] = explicit
            if "unittest" in command:
                one["runner"] = "unittest"
                pattern = re.search(r"-p '?([^' ]+)'?", command)
                if pattern:
                    one["pattern"] = pattern.group(1)
        if one:
            spec[name] = one
    return spec


def cmd_measure(args) -> int:
    workspace = Path(args.workspace).resolve()
    spec = spec_from_glance(args.glance) if args.glance else {}
    for key, value in (json.loads(text_of(Path(args.spec))) if args.spec else {}).items():
        spec[key] = {**spec.get(key, {}), **value}
    names = args.repo or sorted(p.name for p in workspace.iterdir() if p.is_dir() and not p.name.startswith(".") and (p / ".git").exists())
    allow_native = IN_ACTIONS or args.native
    report: dict[str, Any] = {"schema": 1, "measured_in": "actions" if IN_ACTIONS else "local", "repos": {}}
    for name in names:
        repo = workspace / name
        if repo.is_dir():
            report["repos"][name] = measure_repo(repo, spec.get(name, {}), allow_native, set(args.kinds.split(",")) if args.kinds else None)
            row = report["repos"][name]
            print(f"{name:<40} {row['count']!s:>7} {row['method']:<10} {row['kinds']}")
    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    exact = sum(r["method"] == "exact" for r in report["repos"].values())
    print(f"TEST_COUNT_MEASURE=DONE repos={len(report['repos'])} exact={exact} measured_in={report['measured_in']}")
    return 0


def cmd_from_glance(args) -> int:
    """Turn the counts that a glance.json records (measured by the ecosystem's own check_test_counts in Actions) into a report."""
    data = json.loads(text_of(Path(args.glance)))
    repos = {}
    for name, entry in data.get("repos", {}).items():
        tests = entry.get("tests") or {}
        if isinstance(tests.get("count"), int):
            repos[name] = {"count": tests["count"], "method": "exact" if tests.get("method") == "exact" else "approx", "kinds": {"glance": tests["count"]}}
    report: dict[str, Any] = {"schema": 1, "measured_in": "actions" if IN_ACTIONS else "local", "repos": repos}
    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"TEST_COUNT_FROM_GLANCE=DONE repos={len(repos)} exact={sum(r['method'] == 'exact' for r in repos.values())}")
    return 0


def cmd_apply_glance(args) -> int:
    """Write the exactly measured counts of a report into the tests.count of a glance.json (same layout, only the numbers change)."""
    path = Path(args.glance)
    raw = path.read_bytes().decode("utf-8")   # bytes: the line ending of the file is kept
    data = json.loads(raw)
    report = load_report(args.report)
    changed = []
    for name, entry in data.get("repos", {}).items():
        row = report["repos"].get(name)
        tests = entry.get("tests")
        if not row or not isinstance(tests, dict) or row["method"] != "exact" or row.get("partial") or not row["count"]:
            continue
        if tests.get("count") != row["count"]:
            changed.append(f"{name} {tests.get('count')} -> {row['count']}")
            tests["count"] = row["count"]
        if tests.get("method") != "exact":
            changed.append(f"{name} method -> exact")
            tests["method"] = "exact"   # measured by the runner: the glance data says so
    if changed:
        crlf = "\r" + "\n"
        newline = crlf if crlf in raw else "\n"
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False).replace("\n", newline) + newline, encoding="utf-8", newline="")
    print("\n".join(changed) or "no count changed")
    print(f"TEST_COUNT_APPLY=DONE changed={len(changed)}")
    return 0


def load_report(path: str) -> dict:
    data = json.loads(text_of(Path(path)))
    if data.get("schema") != 1 or "repos" not in data:
        raise SystemExit(f"{path}: not a test-counts report (schema 1)")
    return data


def cmd_read(args) -> int:
    if args.artifact:
        slug, _, workflow = args.artifact.partition(":")
        workflow = workflow or "count-tests.yml"
        listing = subprocess.run(["gh", "run", "list", "--repo", slug, "--workflow", workflow, "--status", "success", "--limit", "1", "--json", "databaseId"], capture_output=True, text=True, creationflags=NO_WINDOW)
        runs = json.loads(listing.stdout or "[]") if listing.returncode == 0 else []
        if not runs:
            raise SystemExit(f"no successful run of {workflow} in {slug}")
        with tempfile.TemporaryDirectory() as folder:
            got = subprocess.run(["gh", "run", "download", str(runs[0]["databaseId"]), "--repo", slug, "--name", "test-counts", "--dir", folder], capture_output=True, text=True, creationflags=NO_WINDOW)
            if got.returncode != 0:
                raise SystemExit("artifact test-counts could not be downloaded: " + got.stderr.strip())
            data = load_report(str(Path(folder) / "test-counts.json"))
    else:
        data = load_report(args.report)
    if args.out:
        Path(args.out).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    for name, row in sorted(data["repos"].items()):
        if not args.repo or name in args.repo:
            print(f"{name:<40} {row['count']!s:>7} {row['method']}" if not args.number else row["count"])
    return 0


def manifest_counts(repo: Path) -> list[tuple[str, int]]:
    found = []
    for path in repo.glob("*.project.json"):
        try:
            data = json.loads(text_of(path))
        except ValueError:
            continue
        for key, value in data.items():
            if re.search(r"tests?(_count|count)?$", key, re.I):
                number = value.get("count") if isinstance(value, dict) else value
                if isinstance(number, int) and not isinstance(number, bool):
                    found.append((f"{path.name}:{key}", number))
    return found


def cmd_check(args) -> int:
    data = load_report(args.report)
    workspace = Path(args.workspace).resolve()
    failures, rows = 0, []
    for name, row in sorted(data["repos"].items()):
        if args.repo and name not in args.repo:
            continue
        repo = workspace / name
        if not repo.is_dir() or row["count"] is None or row.get("partial"):   # a partial row does not add up every suite: nothing to compare
            continue
        seen = []
        for readme in README_NAMES:
            if (repo / readme).is_file():
                body = text_of(repo / readme)
                seen += [(readme + " badge", int(n)) for n in BADGE.findall(body)] + [(readme + " row", int(n)) for n in ROW.findall(body)]
        seen += manifest_counts(repo)
        bad = [f"{where}={n}" for where, n in seen if n != row["count"]]
        blocking = row["method"] == "exact" and bool(bad)
        failures += blocking
        rows.append((name, row, seen, bad, blocking))
        flag = "OK  " if not bad else ("FAIL" if blocking else "warn")
        print(f"{flag} {name:<38} real={row['count']} ({row['method']}) documents={len(seen)} {'; '.join(bad)}")
    print(f"TEST_COUNT_CHECK={'FAIL' if failures else 'PASS'} repos={len(rows)} failing={failures}")
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="test_count_reader.py", description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="mode", required=True)
    measure = sub.add_parser("measure", help="count the tests of every repository of a workspace")
    measure.add_argument("--workspace", default="..")
    measure.add_argument("--repo", action="append", default=[])
    measure.add_argument("--spec")
    measure.add_argument("--kinds", help="only these kinds of suite, comma separated (python,cargo,go,js,dart,kotlin,ctest,chost)")
    measure.add_argument("--glance", help="a glance.json: its tests.command entries choose the suites that each documented number adds up")
    measure.add_argument("--out")
    measure.add_argument("--native", action="store_true", help="also run the compiling counters outside Actions (not on a plain PC)")
    glance = sub.add_parser("from-glance", help="make a report from the counts of a glance.json")
    glance.add_argument("glance")
    glance.add_argument("--out")
    apply = sub.add_parser("apply-glance", help="write the exact counts of a report into a glance.json")
    apply.add_argument("report")
    apply.add_argument("glance")
    read = sub.add_parser("read", help="print a report, or fetch the artifact of the latest Actions run")
    read.add_argument("report", nargs="?")
    read.add_argument("--artifact", help="OWNER/REPO[:WORKFLOW]")
    read.add_argument("--repo", action="append", default=[])
    read.add_argument("--number", action="store_true", help="print only the numbers")
    read.add_argument("--out")
    check = sub.add_parser("check", help="compare a report with the READMEs and manifests")
    check.add_argument("report")
    check.add_argument("--workspace", default="..")
    check.add_argument("--repo", action="append", default=[])
    args = parser.parse_args(argv)
    if args.mode == "read" and not (args.report or args.artifact):
        parser.error("read needs a report file or --artifact")
    return {"measure": cmd_measure, "read": cmd_read, "check": cmd_check, "from-glance": cmd_from_glance, "apply-glance": cmd_apply_glance}[args.mode](args)


if __name__ == "__main__":
    raise SystemExit(main())
