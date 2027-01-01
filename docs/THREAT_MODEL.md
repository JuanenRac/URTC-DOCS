<!--
=============================================================================
URTC-DOCS - Threat model of the URTC ecosystem
Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
CC BY-SA 4.0 - see LICENSE.md
=============================================================================
-->

# Threat model

A desk analysis of who could do what to the URTC ecosystem, what stops them today and what does not. It extends the firmware repository's own `docs/CAN_THREAT_MODEL.TXT` (which is the reference for the bus) to the host tools, the distribution of firmware and the repositories. It was not tested against an attacker, and no board exists to test it on. Every row says whether its mitigation is **code** (checked by tests), **setting** (off unless chosen), **requirement** (something the installation must provide) or **none**.

## What is worth protecting

| Asset | Why |
|---|---|
| People and property near a tool head | The heads include a 10 W laser, heater stages (T12 iron, hot air, 3D-printer hotend), a spot welder, an ultrasonic welder, a drill and motors. The firmware README opens with a safety notice. |
| The firmware on the boards | A bad image can brick a board that can then only be recovered over SWD. |
| The signing key | It decides which images a board accepts. |
| The machines and accounts of the author and of users | The updater and the tools run code on a PC. |
| Private material of the author | Notes, credentials, personal addresses must stay out of the public repositories. |

## Who

| Actor | Capability assumed |
|---|---|
| **A node on the bus** (a robot controller that malfunctions, a service laptop, a device added by mistake) | Puts any 11-bit frame with up to 8 bytes on the wires. |
| **Somebody with physical access to a board** | Reads or reprograms it over SWD/JTAG. |
| **A network attacker between a PC and GitHub** | Limited by HTTPS; assumed unable to forge GitHub's certificate. |
| **A holder of the GitHub account or of a repository** | Publishes a commit, a release or an asset. |
| **An operator who makes a mistake** | Clicks the wrong button, flashes the wrong file, uses the wrong bit rate. |
| **A reader of the public repositories** | Reads everything that is published, including history. |

## Scenarios

### On the bus

| # | Scenario | What stops it | Kind | What does not |
|---|---|---|---|---|
| B1 | A rogue or faulty node commands a head: arms the laser (`0x160`, two bytes, no magic), starts a motor, heater, weld or UV pulse. | Nothing on the bus. An actuator watchdog stops the laser, drill, heaters, UV, layer fan and blower when the node stops repeating the frame; the electromagnet, the hotend fan and a stepper move already given are not stopped, and the continuous PWM of the expansion slave depends on the I2C link. | none (watchdog limits the duration) | The command itself. The firmware says this is "a property of the bus, not a bug to be fixed in this firmware". |
| B2 | Hazard created by B1 (laser fire, burn, fire). | A hardware interlock wired in series with the laser line and the driver supply, an enclosure switch or key switch, and an emergency stop that removes actuator power. | requirement (R1, R5) | Anything in software: the interlock line PB9 is software controlled; a "stop" frame is not an emergency stop. |
| B3 | A corrupted or misrouted frame triggers a destructive command (bootloader entry, saved-state erase, feeder reset). | 4-byte magic payloads. | code | A node that knows the magic values, which are published. |
| B4 | A flood of frames, or bus-off, starves the tool head or hides its answers. | The scan-probe impact frame `0x095` has the lowest identifier, so it wins arbitration; error counters are readable (`0x7FB`/`0x7FC`). | code (partial) | Rate limiting does not exist in the firmware; the threat model says it belongs in a gateway, and URTC-GATEWAY does it where it is installed (tested against fakes and a local socket only). |
| B5 | A tool is installed on a bus that is bridged to Wi-Fi or Ethernet. | Nothing in the firmware. URTC-GATEWAY (identifier list, payload check, rate limit, session key) is the software answer where it is installed. | requirement (R3) and a software gateway | The gateway has never run in front of a real bus, every one of its protections can be switched off, and installing it is the operator's decision. |
| B6 | A wrong bit rate on the adapter produces error frames on a running bus. | URTC-FLASHER's and URTC-TESTER's auto-detect only listens (`L`); an explicit rate is the user's choice. | code | A manual wrong choice. |

### On the firmware

| # | Scenario | What stops it | Kind | What does not |
|---|---|---|---|---|
| F1 | A node sends a malicious firmware image through the bootloader protocol. | An Ed25519 record (signed rollback counter included) verified against the public trust table of the bootloader, CRC32, HardwareID, size; the image is verified in a backup slot before it replaces the main slot. The expansion slave checks CRC32, a plain SHA-256 and the main board's confirmation of that image. | code (host-tested pieces; bootloader never run on a board) | Anybody who holds a private key whose public half is in the table. For a bench bootloader that is everyone (its development key is public); for the slave, a node that impersonates the main board on the link bus. |
| F2 | An old, vulnerable but validly signed image is replayed (rollback). | Anti-rollback comparing major, minor and, when both carry one, patch. | code | A one-shot downgrade order exists on purpose: signed with a trusted key (76 bytes in 11 frames on `0x7FD`); it does not skip the signature of the image, only the version order. A legacy flasher that sends no patch can reinstall the same major.minor. |
| F3 | The image-signing key leaks. | Nothing once it has leaked; the private half is kept outside every repository, the table holds a reserved next key for a rotation, and a key can be marked revoked in a new bootloader flashed over SWD. | none after the fact | A flash read-out of a board reveals only public keys, so it gives no signing key. Rotating or revoking needs a new bootloader on every board; no remote command does it. |
| F4 | An image is signed with the public development key. | Official builds carry the release table, which does not hold that key; the manifest says which kind signed the image (`signing_key_kind`). | setting | A board flashed with a bench bootloader trusts the development key, so this scenario is open for it until it is reflashed. |
| F5 | An update is interrupted (power loss, cable pulled). | Update goes to the backup slot; the main slot is touched only after verification; a power loss before the copy leaves the running firmware untouched. | code (by design; not tested on a board) | The README's guarantee covers a power loss *before* the copy starts; what happens to a loss during the page-by-page copy into the main slot is not stated **(not traced)**. |
| F6 | The wrong image is flashed (the slave's image on the main board). | The bootloader's HardwareID check; FLASHER also compares the manifest's `component` and `hardware_id` with the target before the first frame. | code | An image with no manifest, flashed with a key typed at run time. |

### On the distribution and the host tools

| # | Scenario | What stops it | Kind | What does not |
|---|---|---|---|---|
| D1 | A release asset is replaced or corrupted. | The tools compare the image with its published `.sha256` and, when the Ed25519 release signature of the asset is there, verify it against the pinned key of the releases; the bootloader checks the signature of the image. | code | A replacement that also replaces the `.sha256`, the manifest and the release signature (an account that holds the release key) is caught only by the bootloader's signature, which no longer depends on a key that is public. |
| D2 | A download is redirected to a foreign host. | FLASHER accepts only GitHub release assets and the asset hosts GitHub redirects to, checks the host before and after the redirect, and compares sizes. | code | A compromise of GitHub itself. |
| D3 | The operator flashes a development-signed image to a production board. | A red warning; with `require_production_signature` the image is refused. | setting | Off by default; official releases use the release key, bench builds the public development key. |
| D4 | A page or script in WEB-STUDIO sends the wrong frame to a real bus. | Tested rules keep the simulator apart from the real bus; confirmations for dangerous actions; a safe-off path. | code (logic only) | The Web Serial transport has only been driven through a model of the adapter and the board (end-to-end checks in a real Chromium), never a real adapter. |
| D5 | A key typed in at run time is stored. | FLASHER and WEB-STUDIO keep it in memory and do not save it. | code (as documented) | A key written by hand into the local `urtc_config.json` (git-ignored) stays on that PC. |

### On the repositories and the updater

| # | Scenario | What stops it | Kind | What does not |
|---|---|---|---|---|
| R1 | The GitHub account or a repository is compromised and a malicious commit is published. | The updater asks for an explicit confirmation of each project action, builds in a staging directory and keeps a backup; by default (`require`) it refuses an unsigned candidate before reading the manifest and shows the commit, author, signature and changed build scripts before the build check runs. Without a window or a terminal to ask it fails closed. | setting | Both protections can be lowered on purpose (`signature_policy: warn`, `confirm_before_build: false`, or an explicit unattended answer), and then an unsigned commit is installed and the build script runs on the user's PC. A signed commit from a compromised account still passes the signature check. |
| R2 | The dashboard installs a changed updater. | The profile workflow installs the updaters from a fixed revision. | code | The pins are moved by hand. |
| R3 | A private key, address or note reaches a public file. | The public/private boundary check in each CI, the `.gitignore` rule for `.env` files, and `tools/publication_check.py` (with `--history` for removed lines). | code | A secret with no recognisable shape; the check says it proves nothing about absence. |
| R4 | An operator edits a generated file (catalogue, README, banner) and it drifts. | The unit tests and `--check` modes compare the generated files with their source. | code | Nothing prevents the edit, only its survival. |

### On the records of what the programs did (evidence)

| # | Scenario | What stops it | Kind | What does not |
|---|---|---|---|---|
| E1 | A record of a flash, a test or an install is edited after it was written (a failed test made to read as passed). | Every record carries a SHA-256 over all its other fields (`evidence_sha256`); the history, the report and `--verify` list a record whose digest no longer matches as NOT VALID, never leave it out and exit with status 1. | code | Whoever edits a record can also recompute its digest: the digest alone shows an edit by accident, not by a person who knows the shape. |
| E2 | A person who knows the shape edits a record and fixes its digest. | An optional Ed25519 signature over the digest, made with a key that stays on the computer of the user (never printed, never in a record or a repository); an edited record no longer matches it. | setting | Off by default in the tester and the flasher (`sign_evidence`); the exporting updater signs only when asked. An unsigned record proves nothing about who wrote it. |
| E3 | A record is signed by a key that is not the person's. | The reader says whose key it is only by comparison: `--public-key` (a signature by any other key fails the status) or the trusted keys by alias (`trusted_keys`, public keys only); a good signature by a key not in the list is shown as "unknown key". | setting | The alias is a name the reader chose; nothing proves who holds the key, and an unknown key only warns (it does not fail the status). The key is made on first use and nobody vouches for it. |
| E4 | The key file is stolen or a seed is pasted into the trusted keys. | The key file is made with owner-only permissions and its content is never printed; the trusted keys accept only 64 hexadecimal digits under an alias; an error names the file, not the key. | code | A seed is also 32 bytes and cannot be told from a public key by looking; the help says "public keys only". A stolen key file signs anything until the key is replaced and the old one removed from every list. |
| E5 | Signing fails (an unreadable key file) and an unsigned record is taken for a signed one. | Signing fails closed in the tester, the flasher and the updater: nothing is written and the reason is printed; a reader that cannot check a signature says "not checked", never "valid". | code | A reader that does not look at the signature column. |
| E6 | A hostile file is opened in a history, a report or the trace and key lists of WEB-STUDIO (a record nested thousands of levels, a huge line, a value that is not a text, an alias made of markup). | The parsers answer with their own refusal and count it: deterministic property tests with noise and mutated valid inputs hold that none raises, none accepts what it should refuse and everything listed as valid really is; a file of keys is taken whole or not at all; the report escapes every text and carries a policy that forbids scripts and external resources. | code | The tests are samples, not a proof; a parser outside the ones listed is not covered. |

## External review of this ecosystem

A reader from outside the project read the READMEs of the family and concluded that the platform has capabilities that do not exist. The cause was documentation, not code: planned capabilities were written in the present tense, some badges promised more than the code does, and some pages contradicted their own status box. The table puts each claim next to what the repositories contain.

| Claim that was read | Reality |
|---|---|
| Firmware updates are signed and authenticated | The main bootloader checks a CRC32 and an Ed25519 record against a table of public keys and holds no secret; official releases are signed with the release image-signing key. A bench bootloader trusts a public development key (`signing_key_kind: dev`), so anyone can produce an image such a board accepts. The expansion slave relies on the main board to verify the record |
| The firmware runs on FDCAN | The tool controller has the classic bxCAN peripheral and speaks classic frames of at most eight bytes; there is no CAN FD |
| A hardware safety loop protects the heaters and the laser | There is a thermal-runaway guard and a laser lock in software; the guard is tested on a computer with a simulated heater and its limits were never measured on a real heater. The documents ask for a hardware interlock that does not depend on the MCU |
| Real-time execution, S-curve profiles, torque limits | Latency was never measured, there is no S-curve code and there is no torque sensing in the firmware |
| The flashing and test tools are proven | They were tried on a bench with a real board; they are not in daily use, and most of what changed since ran only against a simulator |
| The project has no release | Releases exist; they carry firmware images signed with the release image-signing key; no record says which of them a board has run |
| The tools are `established` | The word means recorded real use. The manifests of the flasher, the tester, the web studio, the rack and the vision tool now say `functional` |

What changed: every README says what is planned and what has only been tested against a simulator, carries a short safety and security status note in the eight languages, and is scanned by `tools/check_claims.py`, which fails when a sentence with a risk word has no status marker next to it and has not been read and put in `data/claims_reviewed.json` by a person. The check runs in the nightly family run and in `tools/check_all.sh`.

## Residual risks, in the order they would matter on a real installation

1. The bus carries unauthenticated commands for devices that can burn or injure; the only mitigation is the installation (R1-R5), which nothing verifies.
2. A board flashed with a bench bootloader trusts the public development key, and the expansion slave trusts the main board over the link bus instead of verifying a signature itself.
3. A key lost or leaked is replaced only by a new bootloader flashed over SWD on every board: no remote command rotates or revokes it.
4. The updater runs remote build scripts; the safer policy (signed commits required, a question before the build check) is the default, but anyone who lowers it, or answers yes for unattended runs, accepts that the repository's scripts run with their permissions.
5. The signature of a record proves that a key and a record belong together, and nothing about who holds the key; the trust store is a list the reader writes. Nothing is signed unless the setting is on.
6. Almost everything above was never tried on a board: one bench trial ran the firmware and the PC tools, with no record of the watchdogs, the thermal guard, the bootloader copy or the interlock being put to the test.

## Out of scope here

Electrical safety of the board itself, EMC, the mechanical design, the security of the robot controller that sits on the other end of the bus, and the HYDRA-UMC and A.R.M.O.R. ecosystems. For the first, the firmware repository's safety notice and its PCB, BOM and pinout documents are the sources.
