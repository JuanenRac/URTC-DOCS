# Changelog

All notable changes to this project are documented here.

## [Unreleased]

- **The old repository template is gone:** the canonical copy of the shared files is only `files/` of URTC-DEVTOOLS. `sync_repo_tools.py` fails and writes nothing when that repository is not next to the others, the check of the copies then compares them with each other, and the virtual ecosystem of the simulation writes its own stand-ins.

- The copies of the shared tools of URTC-DEVTOOLS are current: a check that did not run is not a pass (`build-test` ends with 75), a git that never answers no longer hangs the check of the translations, and the manifest facts read the CI workflows better.
- The template of the repository files is the same set as `files/` of URTC-DEVTOOLS again.
- The At a glance data states the current test counts of the family and what was tried with a real board, in the words each repository uses (new optional `hardware_note` per repository, one text per language).
- `publication_check.py` and `check_all.sh` fail when they find no repository to look at, instead of passing; `--allow-no-repositories` and `URTC_CHECK_ALL_ALONE=1` accept that on purpose.
- The safety documents say which outputs the communication watchdog stops and which it does not, describe the signed downgrade order and the strict default of the updater, follow the first path with today's signature record, and state the bench trial of the tool head; the texts no longer present family runs started by hand as nightly or weekly, and the catalogue and capability matrix are up to date.
- The publication check reads long lines in pieces, names unreadable files and fails when git fails; checks exclude folders by their place inside the repository; the synchroniser leaves files with uncommitted work; the sentences that wait for a review have a ceiling that only goes down; a simulator counts only when a workflow runs it and a missing clone keeps its facts; `bump.py --dry-run` shows the next version; the repository declares its build check and the template lists every shared file.

- **The test counts and the catalogue are current:** `data/glance.json` states the 3913, 1379, 544, 1491, 1034 and 1990 tests of the common, flasher, gateway, tester, updater and web studio suites, and the project catalogue names the current version of every repository.

- **The laser line is named by its real pin:** the security texts say PB9, the line that reaches the drill and laser connector.

## [0.2.5] - Current test counts, stricter release checks of the doctor and tests of the command line

- **The catalogue and the glance data are current:** the catalogue names URTC-COMMON 0.3.9, and `data/glance.json` states the 338 tests of URTC-DEVTOOLS and the 398 of URTC-VISION-TOOL that the suites collect.

- **The test counts of the common, flasher, updater and tester repositories are current:** `data/glance.json` states the 3863, 1359, 1022 and 1477 tests the suites collect.

- **The release and firmware-name checks of the doctor read plain ASCII digits and the whole text:** the newest-release tag, the bundled image name and the version key no longer accept non-ASCII digits or a trailing line feed, and a boolean is no longer taken for the recorded test count of a README. Three tests cover it.

- **The test launchers carry the licence line:** `test.sh` and `test.bat` are taken again from the shared tools, with the same header as in the other family; `tools/devtools.lock.json` holds the new hashes.

- **The glance data states the current test counts of URTC-COMMON and URTC-DEVTOOLS:** 3780 and 191.

- **Tests for the edges of the command line:** `tests/test_cli_edges.py` covers the writing and checking of the brand files and of the READMEs (including Windows line endings and which file is reported as out of date), the forty-finding limit of the publication check and its pass case, the refusal to rewrite the signing table when URTC is not next to the hub, the single-repository filter of the claims check and the refusal of an unknown command. The recorded count and the eight READMEs state 316 tests.

- **The glance data states the counts of the suites of the family:** the exact counts of the host suites and the numbers that the suites of the flasher, the tester, the updater, the vision tool and the web studio collect, so that the READMEs of those repositories and the weekly count agree.

- **The project catalogue states the current versions:** URTC-DEVTOOLS 0.1.2, URTC-DOCS 0.2.4, URTC-GATEWAY 0.1.6, URTC-FLASHER 0.6.7 and URTC-TESTER 0.6.6.

## [0.2.4] - Current catalogue, header check in the shared tool list and recorded test counts

- The README now starts with the name and e-mail of the author.

- **The project catalogue states the current versions:** URTC 0.5.7, URTC-COMMON 0.3.8, URTC-SMART-RACK 0.3.2 and URTC-VISION-TOOL 0.2.6.

- **The shared tool list includes the header check:** `tools/_file_headers.py` is in `SHARED_FILES` (`src/urtc_docs/drift.py`) and in `TEMPLATE.md`, so it is compared across the repositories and kept in their locks; without it a synchronisation removed it from them. `docs/PROJECT_CATALOG.md` lists the current version of the updater. A copy that is exactly the canonical text with the name of its repository counts as equal even when that text names another repository, and a test fails when a file of the template is missing from the list.

- **The recorded test counts of the firmware and of the developer tools follow their suites:** `data/glance.json` says 350 for URTC and 188 for URTC-DEVTOOLS, the numbers their READMEs already state and their suites collect, so the generated sections of both agree with the data again. `docs/PROJECT_CATALOG.md` lists the current versions of the repositories.

- **Every source file names its author and contact address:** the header of the source files, scripts and workflows carries `Copyright (C) 2026 JuanenRac (Electro Hobby 3D)` with the address (only that line changes; code of other makers, generated files and the copies of the shared code are left as they are), and `tools/ci_validate.py` runs the new `tools/_file_headers.py`, which fails when a file lacks it (`--fix` writes it). Tests in `tests/test_file_headers.py`.

## [0.2.3] - Test counts guarded by the CI, current catalogue and a check for paths into user folders

- **The README states the real number of tests:** the sentence of the Testing section in eight languages carried its own copy of the number (297) next to the one in the At a glance table, and both had fallen behind the suite. The sentence now takes the number from `data/glance.json` (one place), the recorded count is the collected one, and the CI runs `tools/check_test_counts.py --repo URTC-DOCS` so a count that drifts fails the check instead of waiting for the weekly measurement. A README without a recorded count is refused instead of written with a wrong number. Tests in `tests/test_process_output_encoding.py` and `tests/test_brand_and_readmes.py`.

- **The recorded counts and the catalogue follow the repositories again:** `data/glance.json` now holds the collected counts of the common code, the developer tools, the flasher, the gateway, the tester and the updater, and the firmware (the Python suite, as before); `docs/PROJECT_CATALOG.md` lists the current versions of the developer tools, this repository, the updater and the other repositories.

- **The test counter no longer mistakes a test name for a collection error:** `parse_pytest` read a parametrized test whose name says "2 errors in" as a failed collection and reported the suite as not countable; it now reads only the summary lines. Test in `tests/test_count_tests.py`.

- **The profile path check is now one of the shared files:** `tools/_profile_paths.py` is in `SHARED_FILES` (`src/urtc_docs/drift.py`), in the template (`template/eh3d-repo-template`, with its line in `TEMPLATE.md`) and in the lock of this repository, so `check_repo_tools.py` compares the copy of every repository and `sync_repo_tools.py` writes it. A test in `tests/test_drift.py` covers the entry and the template copy.

- **A versioned file can no longer name the home folder of a person:** `tools/ci_validate.py` runs the new `tools/_profile_paths.py` (the same check as URTC, URTC-COMMON and the other repositories of the family), which fails when a versioned text file holds a path such as `C:/Users/<name>/...` (with backslashes, or seen from WSL); placeholders such as `x` or `<workspace-root>` are fine. Tests in `tests/test_profile_paths.py`.

- **The dashboard notifier is no longer one of the shared copies:** the shared set of URTC-DEVTOOLS (0.1.1) does not carry `dashboard-dispatch.yml` any more, so the shared-file check, the sync tool, its template, the lock of this repository (now set 0.1.1), the documents that described it and the README text in eight languages stop naming it. A test says it is not in the list.

- **No workflow runs on a timer any more:** the scheduled triggers (and the notice sent to the central dashboard, where there was one) are removed, so GitHub Actions only works on the software of this repository when it changes or when a person starts it.

## [0.2.2] - Current test counts and catalogue, and a publication check that accepts the GitHub automations

- **The recorded test counts are current** for the firmware, the shared code, the flasher, the gateway, the tester, the updater, the vision tool and the web studio.

- **The publication check accepts the two GitHub automations:** the dependency updates and the workflow bot, matched by exact name and address together with the trailer lines they add, no longer block it; any other author, co-author or sign-off line still does.

- **The project catalogue follows the current versions of the tools.**

- **The summary data follow the READMEs of the tester and the vision tool again:** the tester states 1260 tests and the vision tool 274 pytest cases in their own READMEs and badges; the summary data still held older figures, so the nightly check found the status tables of both stale.

## [0.2.1] - Test counts measured by the runners, matching summary data and the signing key statements

- **The number of tests is measured by the runners:** a weekly workflow measures every repository of the family with `tools/test_count_reader.py` (pytest and unittest collection, the web suite, the host assertions of the firmware), keeps the report as an artifact, writes the exact numbers into `data/glance.json` in one pull request and fails when a README says another number; `data/test_counts_spec.json` says which suites a documented number adds up.

- **The summary data match the READMEs again:** the test counts of the gateway, the rack, the tester and the updater follow their READMEs, and three README lines about the 10 A design aim of the expansion driver, the host tests of the rack and the package check of the updater are on the reviewed list.

- The firmware has 88 C host suites in the summary data (it said 87).

- **The capability matrix and the threat model say which key signs the published images:** they still said the official images were signed with the development key.

- **The capability matrix says the published images are signed with the release key:** two lines still named the development key for the images of the newest release, whose manifests say `signing_key_kind: release`, and the asset count in the same row was out of date and is no longer written.

- **The capability matrix reads the maturity of the manifests as they are now:** the flasher, the tester, the web studio, the rack and the vision tool say `functional`, and only the updater says `established`; the note still named three tools as `established`.

- **The summary data count the tests of the web studio as the CI does:** 1862 (it said 1860).

## [0.2.0] - Signature statements from the key files, stricter claim checks and nightly comparison of the compatibility table

- **A repository expected to carry the lock of the shared tools and without it fails the nightly check:** until now it was only counted; `check_repo_tools.py --allow-missing-lock` keeps the old behaviour for a repository that is being added.

- **The signature statements come from the key files of URTC:** the sentence of the safety note about the bootloader keys is one of three closed phrases chosen from `keys/image_trust.json`, the security baseline has a table of who verifies what with which key written from `keys/registry.json`, and the claim check fails when a document of the family still says that the official trust table is empty, when the copy is behind URTC or when a document gives the main bootloader an HMAC key.

- **The catalogue says that the programs carry copies of URTC-COMMON:** it still said that nothing used it.

- **A loose word no longer clears a risky claim of a README:** `check_claims.py` took any "not", "no", "test", "tested", "classic" or "would" in the sentence or next to it as its status. Now a negation counts only in the same clause and next to the risk word; status words such as planned, simulated or never tested still count. `--explain` shows what cleared each sentence. The sentences that passed under the older rule and that nobody has read are listed in `data/claims_pending.json`, are counted on every run and can only leave that list; `--update-reviewed` writes new lines only with `--confirm --reviewer`.

- **The nightly run fails when the compatibility table is left behind:** it and `tools/check_all.sh` run `compat_table.py --check --siblings` of URTC-COMMON over the whole family.

- **The template of the host test runner is the current one:** coverage is the union of the lines the suites run.

- **The test counts and the catalogue follow the repositories.**

- **The test count of URTC-UPDATER follows its new tests.**

## [0.1.9] - Test counts follow the repositories and the tools read other programs as UTF-8

- **The test counts of the table follow the repositories:** URTC-GATEWAY has 292 tests and URTC-TESTER 1184.

- **The test counts of the table follow the repositories:** URTC-SMART-RACK has 792 checks and the tests of URTC are 320.

- **The test counter and the doctor read what other programs print as UTF-8:** on a Windows computer they used the code page, so a name or a message with a character it does not have left the output empty or stopped the program being checked, and the doctor could not print such a line on a redirected output. Checked by tests that stand in for that code page. The testing text of the README states the real count, and a test holds it.
- **The test counts of the table follow the repositories:** the C host suites of URTC are 82 and the tests of URTC-GATEWAY are 256 in `data/glance.json`.

- **The template of the dashboard notice carries the reason for its trigger:** `template/eh3d-repo-template/.github/workflows/dashboard-dispatch.yml` has the same comment on the `workflow_run` trigger as the canonical file of URTC-DEVTOOLS 0.0.8, so the two are equal again.

- **The "At a glance" table can show the C host suites next to the test count:** an entry of `data/glance.json` may carry `also_c_suites` inside `tests`, and the row reads for example `319 (`python -m unittest discover -s tests`), plus 80 C host suites (ctest)` in the eight languages; the counts of URTC and URTC-UPDATER in the data are current, so the nightly comparison finds their READMEs equal.

## [0.1.8] - The nightly comparison over a virtual ecosystem, the lock check of the shared tools and the Ed25519 bootloader documents

- **The README names the lock check of `check_repo_tools.py`:** it counts the repositories of `expected_repositories` that carry no lock, notes them by default (`--allow-missing-lock`) and fails with `--no-allow-missing-lock`; the test count of URTC-GATEWAY in the glance data is current. The eight READMEs are regenerated.

- **The simulated nights cover a deleted lock and an edit whose lock was written again:** the virtual ecosystem has the two events, URTC-DEVTOOLS in it holds the canonical files and the registry of the repositories expected to carry a lock, and the tests fix the verdict of the night for both (the night fails).
- **The lock check compares the copies with the canonical files and counts the repositories without a lock:** with URTC-DEVTOOLS next to the repositories, `check_repo_tools.py` finds an edit whose lock was written again afterwards, and the repositories listed under `expected_repositories` in its registry that carry no lock are counted, as a note by default (`--allow-missing-lock`, kept for one version) and as a failure with `--no-allow-missing-lock`.
- **A repository that carries the shared tool files must carry their lock:** `check_repo_tools.py` reported nothing for a repository whose `tools/devtools.lock.json` had been deleted; it now names it (a repository with none of the shared files is still skipped).
- **The security baseline and the threat model describe the Ed25519 bootloader:** the main bootloader verifies an Ed25519 record against a table of public keys and holds no secret, official releases are signed with the release image-signing key and a bench build trusts a public development key, and the expansion slave relies on the main board to verify the record. The architecture, interfaces, capability matrix, first vertical slice and the safety note of the README (in the eight languages) no longer describe a shared-key HMAC.
- **The nightly comparison runs over a virtual ecosystem, night after night, with faults on purpose:** `urtc_docs/simulation.py` builds a small family in a temporary folder (manifests, shared copies and locks written by the real planner, catalogue, version files, a validation double per repository) and `VirtualEcosystem.night()` runs the same checks as the real night: the structure and the versions of the catalogue, the drift and the locks of the shared tools, the version checks and the validation of each repository, and the scan for anything private. A night fails on a changed structure, a drifted copy, a lock behind the set, a manifest that moved without its source, a failing validation or a leak, and only advises about catalogue versions. 15 tests (`tests/test_simulation.py`) cover each fault and its repair and a week of seven nights. The manifest says `evidence: simulator`; the real nightly over real days, with the family fetched by the workflow, stays to be observed (see `docs/REPOSITORY_TOOLING.md`).

## [0.1.7] - The nightly facts pull request, the shared CAN vectors, the tool synchroniser, the prose review and the document policy check are current

- **The nightly pull request of the computed facts gets its checks without a new secret:** `manifest-facts.yml` now asks for its write permissions in the job (`contents`, `pull-requests`, `issues` and `actions`; the workflow itself only reads), opens the pull request with the token of the run, and starts `ci.yml` on the branch with a dispatch after the push, because GitHub does not start the checks of a branch or pull request made with that token. The checks report on the head commit of the pull request, so it can be merged when they are green. A test keeps the permissions, the dispatch and the absence of secrets.

- **The copy of the shared CAN vectors is current again:** it carries the new magic payload and the new answers of the quick state of the common repository, so the nightly comparison finds the copy equal.

- **The synchroniser of the shared tools keeps the names a copy already has:** a workflow that is triggered by `URTC CI baseline` is no longer rewritten with the name of the folder. A test covers it.

- **The Spanish, German, French and European Portuguese texts of the README and of the Related Projects section were read sentence by sentence:** the programs are called the same way in every language (tester, updater, Web Studio, flasher), the rate of the gateway is a frequency and never a bit rate, capitals in headings and mixed words of another language were corrected, and the generated sections of the other repositories follow the same texts.

- **The shared document policy check is refreshed:** `tools/_doc_policy.py` and `tools/ci_validate.py` are the current copies, which also fail when a build script changes a version and when a script switches into a virtual environment instead of running its python directly. The build and run scripts run the python of the virtual environment directly.

## [0.1.6] - The family check also verifies mincommon: tools/checkall.sh runs the check of URTC-COMMON that compares the mincommon of every manifest with the oldest copy of the shared contracts the repository carries. (and 3 more changes)

- **The family check also verifies `min_common`:** `tools/check_all.sh` runs the check of URTC-COMMON that compares the `min_common` of every manifest with the oldest copy of the shared contracts the repository carries.

- **The test counter reports a data file of the wrong shape as an error instead of crashing, and its failures are tested:** a data file that is a list now gives the same clear message as any unreadable one; a runner that cannot start or times out, a repository counted with unittest, a missing test folder and a repository with no tests documented are covered. The suite has 222 tests.

- **The repository check compares the manifest with what can be computed:** `tools/ci_validate.py` now also runs the shared `tools/sync_manifests.py` offline, which compares the shipped version, the newest released heading of this changelog, the presence of tests and the claimed level of evidence with the manifest. It is part of the shared set of tools, so the copy is pinned by the lock.

- **`tools/sync_manifests.py` is one of the shared files compared and locked in every repository:** the sync tool copies it with the rest of the set. The acceptance of the missing simulation job of the updater is removed because that repository now has the job.

## [0.1.5] - The full build check compiles only on CI or when allowed: tools/buildtest.py prints BUILDTEST=SKIPPED (exit status 2) for the stacks that compile unless it runs on a CI runner or ALLOWLOCALBUILD=1 says so; the light check is... (and 3 more changes)

- **The full build check compiles only on CI or when allowed:** `tools/build_test.py` prints `BUILD_TEST=SKIPPED` (exit status 2) for the stacks that compile unless it runs on a CI runner or `ALLOW_LOCAL_BUILD=1` says so; the light check is not locked.

- **The template carries the lock on local builds in `tools/run_host_tests.py`:** the host C suites compile only on a CI runner or when `ALLOW_LOCAL_BUILD=1` says so, and say SKIPPED anywhere else.

- **The data of the nightly checks follow the repositories again:** the copy of the shared protocol vectors carries the new bootloader frames, `data/glance.json` holds the exact test counts of URTC-COMMON, URTC-DEVTOOLS, URTC-FLASHER and URTC-TESTER and the vitest count of the web studio, and the reviewed list of risky claims holds the sentences about the Ed25519 record that replaced the ones about the HMAC.
- **The build check of the repository is one text for the whole family, with a light mode that CI runs:** `tools/build_test.py` is the same file in every repository of the family (taken from the shared set); what used to differ between its seven variants is data in an optional `tools/build_test.json`. `python tools/build_test.py --check` looks at the manifest, the stack and the files the full check needs and compiles the Python sources, builds and runs nothing, and the baseline step of the workflow now runs it.

## [0.1.4] - A tool counts the tests of the whole family without running them and the set of shared tools has three more files under a verbatim rule

- **A tool counts the tests of the family without running them:** `tools/check_test_counts.py` collects the tests of every repository next to this one (pytest and unittest suites; a suite that needs a C compiler or npm is reported as not countable here, never as zero) and compares the number with `data/glance.json`, failing when a repository documents a different number than it has. `--apply` writes the exact counts into the data file, after which `make_glance.py --apply` rewrites the READMEs.
- **The set of shared tools has three more files and a verbatim rule:** `test.sh`, `test.bat` and `tools/universal_readme_check.py` are shared files of the family (the lock and `check_repo_tools` cover them), and `bump_manifest_version.py` is now one text for the URTC and HYDRA-UMC families. A file that names no repository (`VERBATIM_FILES`) is compared word for word, so a word of the family inside it ("URTC" in a list of families) is never read as the name of a repository.

## [0.1.3] - The threat model and the security baseline follow the new defaults of the updater, the shared tools have a lock file and a design note covers packaging the shared tooling

- **The threat model and the security baseline follow the updater's new defaults:** signed commits and the question before the build check are on by default, a run with nobody to ask fails closed, and the residual risk about remote build scripts says what lowering the protections means.
- **The shared tools have a lock file:** `tools/sync_repo_tools.py` writes `tools/devtools.lock.json` in each repository (the version of the set and the SHA-256 of every shared file it carries) when URTC-DEVTOOLS, the repository that now versions the set, is next to the repositories, and `tools/check_repo_tools.py` compares the lock with the files (an edited copy, a missing file, a file the lock does not list) and with the version of the set (a copy that fell behind). A repository without a lock is not an error yet. URTC-DEVTOOLS is listed in Related Projects, the catalogue and the map of the ecosystem.
- **`status_lights.py` is a shared file of the family:** the template carries it, `check_repo_tools` compares the copies, and the validator of every repository fails when a light of the Project status table is above what the manifest (`maturity`, `evidence`) allows; the own table of this repository follows it.
- **A design note on packaging the shared repository tooling:** `docs/REPOSITORY_TOOLING.md` says what the repositories copy today, what is wrong with copies, the options (copies, a package from git, a subtree or submodule, a package index) and a proposal that keeps the copies and adds a version and a lock file to the set; it is a note, nothing is built, and the copies shared with the sister ecosystems stay out of any change made in one place.

## [0.1.2] - Related projects with a line for each repository, the nightly checks and the universal README

- **Related Projects lists the URTC family:** the section names the repositories of URTC by group, each with one short line about what it is for, and, in one short line each, the sister projects (independent ecosystems of the same author that share the base and the tools), in the eight languages. It no longer says that URTC is part of another ecosystem. The section is written from one text and one list: `tools/make_related.py` puts it in the READMEs of the other repositories of the family (`--check` fails when one differs, and the nightly run does it), and `docs/ARCHITECTURE.md` describes HYDRA-UMC as a sister project.
- **The numbers of At a glance and the reviewed claims follow the new READMEs of the family:** the test counts of the repositories that state them (718, 153, 500, 79, 467, 183, 425, 560 and 531 tests) are in `data/glance.json`, and the sentences about security and safety that the new Security & Safety sections add were read and entered in `data/claims_reviewed.json`.
- **The README of this repository follows the universal layout in the eight languages,** written by `tools/make_readmes.py`: Project status is the second section, and Architecture and Repository Structure are drawn from `docs/architecture.json` and `docs/structure.json` by the shared picture tools, which every repository of the family now carries (and the template holds). `tools/make_glance.py` also writes the "Jump to" line that follows the At a glance table once a README has the Architecture section.
- **The layout of the README is checked in the CI:** the validator runs `tools/universal_readme_check.py` and lists, as a warning, what differs from the universal layout of the README.

- **The At a glance and Project status checks follow the universal layout:** Project status may sit right after At a glance with the traffic-light icon (the shared README sections put it there), and the marker comment that opens it is not read as part of the At a glance table.
- **The nightly run also checks that the checks leave every repository untouched:** after the own validation of each repository, its working tree must be exactly as it was (a check that rewrites a tracked file, or leaves a new file that is not ignored, is reported). The test count of the rack in the "At a glance" data is current.

## [0.1.1] - The dev dependencies are closed with hashes and the types are checked and a static check on every push

- The architecture, the interfaces, the capability matrix, the security baseline, the threat model and the first slice describe the shared code, the gateway, the signed packages, the offline copy of the web studio and the current test counts, and no longer list disagreements that were solved; the project tree of the README lists the data and the template.
- **The dev dependencies are closed with hashes and the types are checked:** `requirements-dev.lock` pins every package the tests need, with the hash of every file (the CI and the build scripts install it with `--require-hashes`, then the project itself without dependencies), and `mypy` runs on `src` and `tools` in the CI (thirteen findings fixed with casts and annotations, no behaviour changed).
- **A static check on every push:** `ruff.toml` (unused names, exception chaining and syntax errors, the rules the flasher and the tester already ran) and a step of the CI that runs `ruff check .` with a pinned ruff; it found an unused import and an f-string without placeholders, now fixed.
- The capability matrix lists the virtual board in the flasher and in the tester, the trace replay and the Black Box viewer of the web studio.
- The CI holds the tests to a coverage floor of 84 percent of the package (measured 92; `pytest-cov` is in the `dev` extra).

## [0.1.0] - Capability matrix and family tables brought up to date

- **The capability matrix lists what the tester and the web studio gained:** the headless mode with test plans and the simulated head, and the heater PID panel, each at the level its evidence supports (emulated in the tester, local in the web studio), with the limits stated.

- **The matrix lists the other new capabilities:** the list of official images for a bare board in the flasher, and the CRC-8 that the rack and the vision tool now share, each at the level its evidence supports.

- **The project catalogue follows the manifests:** the versions of the seven repositories that were released together are current in `docs/PROJECT_CATALOG.md`.

- **The test counters of the family tables are measured again:** URTC-COMMON shows 337 tests and URTC-FLASHER 466 in their At a glance tables, instead of the numbers from earlier versions.

## [0.0.9] - Repository template and the gateway joins the family

- **A repository template** (`template/eh3d-repo-template`): the canonical copy of the files every repository carries as the same file, with the name of the repository as `<REPO>`. `tools/sync_repo_tools.py` writes it into the repositories (keeping the line endings of each copy; without `--apply` it only lists the differences) and `tools/check_repo_tools.py` now compares the copies with the template instead of with the majority.
- URTC-GATEWAY joins the family: the map, the catalogue, the list of related projects and the glance data know it.

## [0.0.8] - A check of the files every repository shares

- `tools/ci_validate.py` fails when a versioned file has the name of a Windows path (a colon, the character a file system uses to store one, or a first folder named like a drive or a user profile): a path handed to WSL without translation once put build output inside a repository. The same check (`tools/_tracked_names.py`) is in every URTC repository.
- **The shared-file check also compares the dashboard notifier**: `tools/check_repo_tools.py` now reads `.github/workflows/dashboard-dispatch.yml` of every repository next to the documentation-policy, README-parity and version-bump tools, and reports the repository whose copy differs (the name of the repository and the line endings do not count). The notifier runs after the CI of a push to `main` finished green (`workflow_run`), no longer on the push itself.
- The `build-test` scripts use the interpreter named by `URTC_PYTHON` (which URTC-UPDATER sets to its own) and, without it, the first `python3` or `py -3` found.
- **New check `tools/check_repo_tools.py`** (module `drift`, 7 tests, also `run.sh repo-tools`): the files every repository carries as the same copy (`tools/_doc_policy.py`, `tools/_readme_parity.py`, `bump_manifest_version.py`) are compared across the repositories next to this one, the name of the repository and the line endings being the only thing allowed to differ; the text most repositories share is the reference and a repository that differs is named with its first differing line. It runs in `tools/check_all.sh` and in the nightly ecosystem check, and the README of each language lists it in eight languages.
- The brand generator no longer writes the banner of this repository: it is made, like every project banner, by the profile's `tools/project_banner.py`, and the generator keeps the icon and the map of the families.
- The banner follows the animated style of the ecosystem banners, with the name, the kind and the technologies of the project.
- The architecture and capability documents describe the Qt Quick window as the only window of the flasher and the tester, and the project catalogue follows the shorter manifest notes.
- The manifest declares how far the project has been shown to work (`evidence`: host-test) and `tools/ci_validate.py` checks the value.

## [0.0.7] - The capability matrix lists the multinode extension

- docs/CAPABILITY_MATRIX.md has a row for several tool heads on one CAN bus: implemented in the main firmware behind a switch that is off by default, Local level (host tests only), nothing tried on boards and no host program using it yet.

## [0.0.6] - An explicit bump command: building never changes the version

- Building no longer changes the version: build.sh and build.bat only read it, and raising it is the explicit `python bump.py` step. The README sources and the eight generated READMEs say so.
- Every licence statement and source header says GPL-3.0-or-later.

## [0.0.5] - The doctor: one report on the machine and on every repository

- New tool tools/urtc_doctor.py (command doctor of the package): one report with the tools of the machine (Python, git, Node, the ARM compiler, PySide6, pytest, serial ports, which are only listed), the versions of every repository (manifest, version in its source file and newest CHANGELOG entry must agree), every copy of URTC-COMMON (as locked, and not behind URTC-COMMON when it is next to this repository), the firmware bundled by URTC-FLASHER and URTC-WEB-STUDIO (consistent with its manifests, and the same images in both), the own validation of every repository and the checks of this one.
- --fast leaves out the checks that start other programs, --online compares the bundled firmware with the newest firmware release on GitHub (a pre-release counts); every line is PASS, FAIL, WARN or SKIP, a check that could not run is never a PASS, and the exit status is non-zero on a FAIL and when nothing could be checked. 19 tests.
- The README (all eight languages) documents the doctor next to the other tools.
- bump_manifest_version.py prints URTC instead of the name of another ecosystem.
- The At a glance tables of the repositories that were behind their manifest were refreshed.
- The nightly workflow also runs the doctor (--fast), so a version that disagrees with its source file or changelog, a copy of URTC-COMMON that was edited or fell behind, and bundled firmware that differs between the flasher and the web studio are reported the night they appear.

## [0.0.4]

- New check `tools/check_claims.py` (module `claims`, 12 tests): it reads the English README of every repository of the ecosystem and fails when a sentence has a risk word (E-STOP, interlock, real-time, signed, FDCAN, torque, certified, ...) and no status marker next to it, unless the line is in `data/claims_reviewed.json`.
- The nightly run and `tools/check_all.sh` run the claim check; the README documents the rule in the eight languages and carries the short safety and security status note.
- `docs/THREAT_MODEL.md` has a section that sets the capabilities a reader from outside concluded from the READMEs against what the repositories contain.
- The glance data and the catalogue follow the maturity that the manifests now declare.

## [0.0.3] - URTC-COMMON joins the family

- **New repository in the family:** URTC-COMMON (the CAN protocol as data: a machine-readable specification, generated C, TypeScript and Python code, conformance vectors and the Python transports) is now in the Related Projects section of the eight READMEs, in the generated project catalogue, in the At a glance data and in the map of the ecosystem, on its own row because it sits between the host tools and the operations repositories.
- **CAN protocol note and interface table:** `docs/CAN_PROTOCOL_DUPLICATION.md` has a status paragraph (items 1, 3, 4 and 5 now exist in URTC-COMMON, nothing imports it yet, and the two identifiers the firmware implements that no prose or tool describes), and `docs/INTERFACES.md` and `docs/ARCHITECTURE.md` say that a test now compares the copies with the specification.

## [0.0.2] - The At a glance tables

- **At a glance:** `tools/make_glance.py` inserts, or rewrites in place, the At a glance table in the README and its seven translations of every repository of the ecosystem, written from the manifest of each repository (version, maturity, stack, target) and from `data/glance.json` (test count when it is known, target, and one hardware statement chosen from a closed vocabulary that is translated once in the eight languages). It keeps the line endings of each file, never duplicates the section, and `--check` fails when a section is missing, misplaced or stale; `--repo NAME` limits it to one repository.
- **After a version bump:** run `python tools/make_glance.py --apply --repo NAME` to refresh the Version cell of that repository.
- **Nightly check:** the nightly workflow and `tools/check_all.sh` now compare the At a glance tables of all the sibling repositories with their manifests, so a table that was not refreshed after a version bump is reported.
- **This README:** the table of this repository is written by the same tool, so the labels are the ones used in the other repositories.

## [0.0.1] - The documentation and tooling hub of the ecosystem

- **Documents:** the architecture (boards, CAN bus, tool heads, host tools, data flows, trust boundaries), the interfaces and who owns each contract, the capability matrix (what is proven in software and what needs a board, project by project), the security baseline, the threat model, the first vertical slice and the generated project catalogue. They are written from the READMEs, manifests, changelogs and documents of the other repositories, and mark what could not be traced.
- **CAN protocol study note:** `docs/CAN_PROTOCOL_DUPLICATION.md` records that the CAN protocol is implemented three times (URTC-FLASHER, URTC-TESTER, URTC-WEB-STUDIO) from one prose reference, lists the places where the copies already differ, and describes what a shared specification with conformance vectors would hold. Nothing of it is built: it is a pending decision of the owner.
- **Project catalogue:** `tools/make_catalog.py` writes the table from the manifests found next to this repository (`--check` for the whole table, `--check-structure` for which repositories exist and of what kind), with one curated sentence per repository.
- **Brand:** `tools/make_brand.py` writes the banner, the icon and the map of the ecosystem in the look of URTC.
- **READMEs:** `tools/make_readmes.py` writes the README of this repository in the eight languages (English, Spanish, French, Italian, German, Chinese, Japanese and European Portuguese) from one source, with the same sections and links in each.
- **Publication check:** `tools/publication_check.py` looks, in every repository of the ecosystem, for private keys, public IP addresses, personal e-mail addresses, tracked secret files, names of private documents, internal tracking codes, commits by someone else or with a co-author trailer, and (with `--history`) for lines that were committed and later removed. A key header or an address inside a test fixture, four small numbers that look like a version, and the name of an AI provider in a commit message are findings to review, not blocks.
- **Ecosystem check:** `tools/check_all.sh` runs the own `tools/ci_validate.py` of every repository next to this one and prints one PASS, FAIL or SKIP line each (a skipped check is never reported as a pass), then the checks of this repository.
- **CI:** the baseline workflow runs the shared validation, the generator checks and the unit tests, also on Windows; a nightly workflow fetches the other repositories and compares them.
- **Shared checks:** `tools/ci_validate.py`, `tools/_doc_policy.py`, `tools/_readme_parity.py`, `tools/build_test.py` and `bump_manifest_version.py` are the copies used by the other URTC repositories, not re-implemented here.
