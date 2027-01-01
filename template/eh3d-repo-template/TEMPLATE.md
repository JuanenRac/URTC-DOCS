# Repository template

The canonical copy of the files that every repository of the family carries as the same file. The name of the repository is
written `<REPO>` here and replaced by the real name when a file is put into a repository; the line endings of each copy are kept.

| File | What it is |
|---|---|
| `tools/_doc_policy.py` | the documentation policy check |
| `tools/_file_headers.py` | the check that every source file names its author and contact address in its header |
| `tools/_profile_paths.py` | the check that no versioned text file names the home folder of a person |
| `tools/_readme_parity.py` | the check that the eight READMEs have the same sections and links |
| `tools/_tracked_names.py` | the check for versioned files named like a Windows path |
| `tools/pretty_run.py` | the live panel of the build and test scripts (a line per step, the number of tests, a summary) |
| `tools/_readme_svg.py`, `tools/make_architecture.py`, `tools/make_structure.py` | the pictures of the README: the Architecture diagram (from `docs/architecture.json`) and the Repository Structure tree and picture (from `docs/structure.json`); see their documentation in the shared tools repository of the family |
| `bump_manifest_version.py` | the manifest version bumper |
| `tools/build_test.py`, `tools/run_host_tests.py` | the build check that changes no version, and the runner of the host tests |
| `tools/status_lights.py` | the check that no light of the "Project status" table is above what the manifest allows |
| `tools/universal_readme_check.py` | the check of the common layout of the README |
| `test.sh`, `test.bat` | the launchers of the tests |

```
python tools/sync_repo_tools.py            # list the copies that differ from the template
python tools/sync_repo_tools.py --apply    # write the template into those repositories
python tools/check_repo_tools.py           # fail when a copy differs (it compares with this template)
```

Edit a file here, run the synchroniser, and commit each repository: never edit one copy by hand. The files a repository may
legitimately differ in (its CI workflow, its build check, its validation) are not part of the template; they have their own marked
sections inside the file of each repository.
