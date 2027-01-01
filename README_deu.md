<!-- =============================================================================
URTC-DOCS
Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/URTC_DOCS_BANNER.svg" alt="URTC-DOCS banner" width="100%">
</p>

# 📚 URTC-DOCS

<p align="center"><a href="README.md">🇺🇸 English</a> | <a href="README_spa.md">🇪🇸 Español</a> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | 🇩🇪 <b>Deutsch</b> | <a href="README_zho.md">🇨🇳 简体中文</a> | <a href="README_jpn.md">🇯🇵 日本語</a> | <a href="README_por.md">🇵🇹 Português</a></p>

### Architektur, Schnittstellen, Sicherheitsbasis und die Wahrheit über das, was belegt ist

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Format-Markdown-083fa1.svg" alt="Format">
  <img src="https://img.shields.io/badge/Languages-8-00E5FF.svg" alt="Languages">
  <img src="https://img.shields.io/badge/Version-0.2.5-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-0F6CBD.svg" alt="Maturity">
</p>

---

**Ehrlicher Zwischenstand: Was heute wirklich läuft:** dieses Repository enthält Dokumente und kleine Werkzeuge. Die Werkzeuge (der Katalog-Generator, der Marken-Generator, der README-Generator, die Veröffentlichungsprüfung und die Familienprüfung) sind echt und haben Unit-Tests, die in der CI laufen; ein von Hand gestarteter Workflow führt sie gegen die übrigen Repositories der Familie aus. Die Dokumente sind aus den READMEs, Manifesten, Änderungsprotokollen und Dokumenten dieser Repositories geschrieben, wie sie für diese Version gelesen wurden, und eine Aussage, die sich nicht auf ein Repository zurückführen ließ, ist als solche gekennzeichnet. Nichts davon ist ein Hardwaretest: Die Fähigkeitenmatrix sagt für jede Fähigkeit, ob sie nur simuliert, auf einem Computer getestet oder auf echter Hardware ausgeführt wurde, und Firmware und PC-Werkzeuge wurden nur am Prüfplatz mit einer echten Platine erprobt, nicht im täglichen Einsatz.

---

> **Stand von Sicherheit (Safety) und Security:** Dieses Ökosystem ist kein zertifiziertes Sicherheitssystem, und die Werkzeugkopfplatine wurde bisher nur auf der Werkbank erprobt, nicht im täglichen Einsatz. Der Haupt-Bootloader prüft Firmware-Images mit CRC32 und einem Ed25519-Eintrag gegen eine Tabelle öffentlicher Schlüssel und speichert kein Geheimnis; offizielle Releases sind mit dem Image-Signaturschlüssel der Releases signiert, Bench-Builds vertrauen dagegen einem öffentlichen Entwicklungsschlüssel (`signing_key_kind: dev`), sodass jeder ein von einem Bench-Bootloader akzeptiertes Image erzeugen kann; der Stopp über CAN, mehrere Köpfe an einem Bus und das Werkzeugmagazin wurden nicht auf Platinen erprobt. Lesen Sie die [Sicherheitsbasis](docs/SECURITY_BASELINE.md) und das [Bedrohungsmodell](docs/THREAT_MODEL.md), bevor Sie sich bei der Sicherheit einer Person auf eine Aussage in diesem Repository verlassen.

## 📋 Auf einen Blick

| | |
|---|---|
| Version | `0.2.5` |
| Reifegrad | Funktionsfähig |
| Tests | 328 |
| Technik | Markdown / Mermaid / Python / SVG |
| Ziel | Der PC der Person, die es benutzt |
| Auf echter Hardware | Nicht zutreffend: nichts hiervon läuft auf Hardware |

**Weiter zu:** [Überblick](#-überblick) · [Architektur](#-architektur) · [Schnellstart](#-schnellstart) · [Tests](#-tests) · [Struktur](#-struktur-des-repositorys) · [Verwandte](#-verwandte-projekte)

## 🚦 Projektstatus

🟢 fertig und überprüft · 🟡 funktioniert, mit bekannten Grenzen · 🟠 halb fertig oder nicht überprüft · 🔴 nicht gemacht oder funktioniert nicht. Nichts ist grün, wenn es nie auf echter Hardware lief.

| Teil | Status | Was das Repository belegen kann |
| --- | :---: | --- |
| Software | 🟢 | Die Generatoren für Katalog, Marke und READMEs sowie die Prüfungen von Veröffentlichung, Aussagen und Familie laufen auf einem Computer; keine Hardware beteiligt. |
| Tests | 🟢 | Die Testsuite besteht bei jedem Push in der CI, unter Linux und unter Windows. |
| Prüfungen über die Familie | 🟡 | Der von Hand gestartete Familienlauf holt jedes Repository der Familie und vergleicht deren Übersichtstabellen, Aussagen und die Struktur des Katalogs; eine veraltete Version im Katalog wird gemeldet, lässt den Lauf aber nicht scheitern. Simulierte Nächte über ein virtuelles Ökosystem üben dieselben Prüfungen (Fehler, Reparaturen, Releases); Nächte über echte Tage wurden noch nicht beobachtet. |
| Sicherheitsdokumente | 🟡 | Die Sicherheitsgrundlage und das Bedrohungsmodell sind aus den anderen Repositorys geschrieben, so wie sie gelesen wurden; niemand außerhalb des Projekts hat sie geprüft. |
| Dokumentation | 🟡 | README in acht Sprachen und Referenzdokumente; die Übersetzungen wurden nicht von Muttersprachlern geprüft. |

## 🎯 Überblick

<p align="center">
  <img src="images/URTC_ECOSYSTEM.svg" alt="URTC ecosystem" width="100%">
</p>

Das Bild unten zeigt die Repositories von URTC, den CAN-Bus, der die Platinen und die PC-Werkzeuge verbindet, und die Verbindungen, die ihre Dokumente behaupten.

* [Architektur](docs/ARCHITECTURE.md): Schichten, Datenflüsse, Ports und Vertrauensgrenzen.
* [Schnittstellen](docs/INTERFACES.md): wem jeder Vertrag gehört und wo er dokumentiert ist.
* [Fähigkeitenmatrix](docs/CAPABILITY_MATRIX.md): was in Software belegt ist und was Hardware braucht, Projekt für Projekt.
* [Sicherheitsbasis](docs/SECURITY_BASELINE.md): was der Code durchsetzt und was noch fehlt; und das [Bedrohungsmodell](docs/THREAT_MODEL.md).
* [Erster vertikaler Schnitt](docs/FIRST_VERTICAL_SLICE.md): der kleinste durchgehende Pfad, den es heute gibt.
* [Duplizierung des CAN-Protokolls](docs/CAN_PROTOCOL_DUPLICATION.md): das Protokoll ist dreimal aus einem Text heraus implementiert; was eine gemeinsame Spezifikation enthalten würde.
* [Projektkatalog](docs/PROJECT_CATALOG.md): jedes Repository des Ökosystems, aus seinem eigenen Manifest geschrieben.
* **Werkzeuge:** `make_catalog.py` schreibt den Katalog, `make_brand.py` das Banner, das Symbol und die Familienkarte, `make_readmes.py` die acht READMEs dieses Repositorys, `publication_check.py` sucht vor einer Veröffentlichung nach allem Privaten, und `check_all.sh` führt die eigenen Prüfungen jedes Repositorys der Familie aus und gibt je eine Zeile PASS, FAIL oder SKIP aus. `make_glance.py` schreibt die Tabelle Auf einen Blick jedes Repositorys aus dessen Manifest und aus `data/glance.json` (`--check` vergleicht, `--apply` schreibt); nach einer Versionserhöhung aktualisiert `python tools/make_glance.py --apply --repo NAME` die Tabelle dieses Repositorys. `check_claims.py` liest das englische README jedes Repositorys der Familie und schlägt fehl, wenn ein Satz ein Risikowort enthält (E-STOP, Verriegelung, Echtzeit, signiert, mTLS, FDCAN, YOLO, KI-gesteuert, autonom, zertifiziert, ...) und daneben keine Statusmarkierung steht (geplant, nicht implementiert, optional, standardmäßig aus, simuliert, nicht getestet, ...) und keine ausdrückliche Verneinung (not, no, never, without, ...) im selben Satzteil neben dem Risikowort steht, es sei denn, eine Person hat diese Zeile neben dem Code gelesen und in `data/claims_reviewed.json` eingetragen. Die Wörter test, tested, classic und would genügen nicht mehr, und `--explain` zeigt, was jeden Satz entlastet hat. Die Zeilen, die nach der früheren, lockereren Regel durchgingen und noch von niemandem gelesen wurden, stehen in `data/claims_pending.json`: Sie werden bei jedem Lauf gezählt, kein Befehl ergänzt diese Liste, und `--update-reviewed` schreibt eine neue Zeile nur mit `--confirm --reviewer NAME`. `check_repo_tools.py` vergleicht die Dateien, die jedes Repository als dieselbe Kopie führt (die Prüfungen der Dokumentationsrichtlinie und der README-Parität, das Werkzeug zum Erhöhen der Manifestversion), und schlägt fehl, wenn eine abweicht. `sync_repo_tools.py` schreibt die kanonische Kopie dieser Dateien (`template/eh3d-repo-template`) in jedes Repository und behält dabei die Zeilenenden jeder Datei; ohne `--apply` listet es nur auf, was sich ändern würde. Dieselben Werkzeuge schreiben und prüfen in jedem Repository eine Sperrdatei, `tools/devtools.lock.json` (die Version des gemeinsamen Satzes aus URTC-DEVTOOLS und das SHA-256 jeder gemeinsamen Datei): Gemeldet werden eine bearbeitete Kopie, eine fehlende Datei, eine Datei, die die Sperrdatei nicht aufführt, oder eine Kopie, die hinter dem Satz zurückgeblieben ist. `status_lights.py` ist eine der gemeinsamen Dateien: Der Validator jedes Repositorys schlägt fehl, wenn ein Licht seiner Tabelle Project status über dem liegt, was sein Manifest (`maturity`, `evidence`) erlaubt. `check_repo_tools.py` zählt außerdem die Repositories, die die Sperrdatei führen müssen (`expected_repositories` von URTC-DEVTOOLS) und keine haben: Dafür schlägt es fehl; `--allow-missing-lock` vermerkt sie nur (für ein Repository, das gerade hinzukommt). `urtc_doctor.py` ist der einzige Einstiegspunkt: ein Bericht über die Werkzeuge des Rechners (Python, git, Node, den ARM-Compiler, PySide6, serielle Ports), die Versionen jedes Repositorys (Manifest, Quelldatei und neuester Changelog-Eintrag), die Kopien von URTC-COMMON und die vom Flasher und vom Web Studio mitgelieferte Firmware, die Validierung jedes Repositorys und die Prüfungen dieses Repositorys; `--fast` lässt die Validierungen weg und `--online` vergleicht die mitgelieferte Firmware mit dem neuesten Release.

## 🧩 Rolle in URTC

URTC-DOCS ist das Gedächtnis des Ökosystems: der Ort, an dem Architektur, Schnittstellen, Sicherheitsbasis und Fähigkeitenmatrix liegen und an dem die Werkzeuge aufbewahrt werden, die alle Repositories nebeneinander vergleichen. Jedes Repository behält sein eigenes README, seine Tests und seinen Vertrag; dieses sagt, wie sie zusammenpassen und was wirklich belegt wurde.

## 🏛️ Architektur

<p align="center">
  <img src="images/architecture.svg" alt="Architektur von URTC-DOCS: was es liest, was es enthält und was es speist" width="100%">
</p>

Wie die Teile dieses Repositorys zusammenpassen. Das Bild wird aus `docs/architecture.json` gezeichnet und gegen den Code geprüft.

## 🚀 Schnellstart

**Voraussetzungen:** Python 3.10 oder neuer; pytest für die Tests

```bash
python tools/make_catalog.py --check                 # der Katalog ist aktuell (braucht die Repositories neben diesem)
python tools/make_brand.py --check                   # Banner, Symbol und Karte sind aktuell
python tools/make_readmes.py --check                 # die acht READMEs sind aktuell
python tools/make_glance.py --check                  # die Tabellen Auf einen Blick der Familie sind aktuell (braucht die Repositories neben diesem)
python tools/publication_check.py                    # nichts Privates würde mit einer Veröffentlichung hinausgehen
python tools/check_claims.py --require-siblings      # kein README nennt eine riskante Fähigkeit ohne ihren Status (braucht die Repositories neben diesem)
python tools/check_repo_tools.py --require-siblings  # die Dateien, die jedes Repository als dieselbe Kopie führt, sind gleich (braucht die Repositories neben diesem)
bash tools/check_all.sh                              # die Prüfungen jedes Repositorys, eine Zeile je Repository
python tools/urtc_doctor.py                          # der Doctor: ein Bericht über diesen Rechner und jedes Repository
python -m pytest tests -q                            # die Unit-Tests der Werkzeuge
```

## 🧪 Tests

Die Suite hat 328 Tests (`python -m pytest tests -q`). Sie führen die Generatoren für Katalog, Marke, Auf-einen-Blick-Tabellen, Statustabellen und READMEs auf Testdaten aus, die Prüfungen von Aussagen, geteilten Dateien, Veröffentlichung und den Doctor, die Konformitätsvektoren der CAN-Notizen und stellen sicher, dass die READMEs dieses Repositorys genau das sind, was der Generator schreibt.

## 🏗️ Build und Veröffentlichung

`build.sh` / `build.bat` installieren das Paket und führen die Tests aus, und `build-test.sh` / `build-test.bat` prüfen, ohne zu installieren; keines ändert eine Version.

## 📂 Struktur des Repositorys

<p align="center">
  <img src="images/repository-structure.svg" alt="Struktur des Repositorys URTC-DOCS" width="100%">
</p>

<details>
<summary>Textversion des Baums</summary>

```text
URTC-DOCS/
├── docs/                                              Architektur, Schnittstellen, Fähigkeitenmatrix, Sicherheitsbasis, Bedrohungsmodell und der erzeugte Katalog
├── src/urtc_docs/                                     die Werkzeuge als Paket: Katalog, Marke, READMEs, Auf einen Blick, Status, Prüfungen
├── tools/                                             dünne Skripte über dem Paket, check_all.sh und die gemeinsamen CI-Prüfungen
├── data/                                              die Zahlen von Auf einen Blick und die geprüften Aussagen
├── template/                                          die kanonische Kopie der Dateien, die alle Repositorys teilen
├── tests/                                             Unit-Tests der Werkzeuge
├── brand/                                             das Symbol
├── images/                                            Banner und Bilder dieses READMEs
├── .github/                                           CI-Workflow sowie Vorlagen für Issues und Pull Requests
├── build.sh build.bat                                 Build-Skripte
├── build-test.sh build-test.bat                       Build- und Testskripte, die im Repository nichts ändern
├── test.sh test.bat                                   führen die Tests aus
├── run.sh run.bat                                     starten das Programm
├── urtc.project.json                                  Manifest: Version, Rolle, Reifegrad und Build-Befehl
├── CHANGELOG.md                                       was sich in jeder Version geändert hat
├── SECURITY.md SUPPORT.md                             Sicherheitsrichtlinie und Support
├── CONTRIBUTING.md CODE_OF_CONDUCT.md                 wie man mitwirkt, und der Verhaltenskodex
├── .gitattributes .gitignore                          Git-Einstellungen
├── bump.py bump_version.py bump_manifest_version.py   Skripte, die die Version erhöhen
├── LICENSE LICENSE.md                                 Software- und Dokumentationslizenz
└── pyproject.toml requirements-dev.lock ruff.toml     Paket, festgelegte Werkzeuge und Lint-Einstellungen
```

</details>

## 🗺️ Roadmap und bekannte Grenzen

**Bekannte Grenzen heute**

* Die Sicherheitsbasis und das Bedrohungsmodell sind aus den anderen Repositories geschrieben, wie sie gelesen wurden; niemand außerhalb des Projekts hat sie geprüft.
* Der von Hand gestartete Familienlauf holt jedes Repository der Familie und vergleicht deren Übersichtstabellen, Aussagen und Katalogstruktur; eine veraltete Version im Katalog wird gemeldet, lässt den Lauf aber nicht fehlschlagen.
* Die Dokumente beschreiben Software; es ist keine Hardware beteiligt, und keine Aussage über Platinen wurde auf einer Platine geprüft.

**Als Nächstes**

* Katalog, Auf-einen-Blick-Tabellen und Fähigkeitenmatrix aktuell halten, wenn sich die Repositories ändern.

## 🌍 Sprachen

README und Texte gibt es auf Englisch, Spanisch, Französisch, Italienisch, Deutsch, Chinesisch, Japanisch und europäischem Portugiesisch.

## 🔗 Verwandte Projekte

URTC besteht aus unabhängigen Repositories mit jeweils eigener Version, eigenen Tests und eigenem README. Das ist die Familie, nach Gruppen:

* **URTC Tool Platform:**
  * [URTC](https://github.com/JuanenRac/URTC) - Firmware der Werkzeugkopf-Platine (25 Werkzeugprofile, CAN-Bootloader) und die Referenz des CAN-Protokolls.
  * [URTC-COMMON](https://github.com/JuanenRac/URTC-COMMON) - das CAN-Protokoll einmal als Daten geschrieben (Spezifikation, erzeugte Tabellen, Konformitätsvektoren) und der Code, den die Programme teilen.
  * [URTC-FLASHER](https://github.com/JuanenRac/URTC-FLASHER) - Desktop-Werkzeug, das die Platinen-Firmware über CAN oder über SWD/JTAG aktualisiert.
  * [URTC-GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY) - Gateway vor dem CAN-Bus: lässt nur gelistete Kennungen durch, begrenzt ihre Rate und verlangt einen Sitzungsschlüssel.
  * [URTC-SMART-RACK](https://github.com/JuanenRac/URTC-SMART-RACK) - hardwareunabhängige C-Logik und Befehlsprotokoll für eine Werkzeugablage mit Vorheizen und Lebenszyklusverfolgung.
  * [URTC-TESTER](https://github.com/JuanenRac/URTC-TESTER) - Desktop-Live-Tester für den CAN-Bus, der die Bedienelemente und die Telemetrie des von einer Platine gemeldeten Werkzeugprofils zeigt.
  * [URTC-VISION-TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL) - Sensor-Frame-Protokoll in C und ein Python-Thermo-/RGB-Begleiter für einen Inspektions-Werkzeugkopf.
  * [URTC-WEB-STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO) - Browser-App, die die Platine über Web Serial und SLCAN flasht und testet, ohne Installation.
* **Ecosystem Operations:**
  * [URTC-DEVTOOLS](https://github.com/JuanenRac/URTC-DEVTOOLS) - die gemeinsamen Repository-Werkzeuge der Familie als versionierter Satz, mit einer Sperrdatei, die eine bearbeitete von einer veralteten Kopie unterscheidet.
  * **URTC-DOCS** (dieses Repository) - Architektur, Schnittstellen, Sicherheitsbasis und erzeugter Katalog des Ökosystems sowie die Werkzeuge, die alle Repositories vergleichen.
  * [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) - Desktop-Werkzeug, das die Repositories der URTC-Familie erkennt, installiert und aktualisiert, jeweils eine ausdrückliche Aktion.

**Schwesterprojekte (unabhängig, mit derselben Basis und denselben Werkzeugen):**

* **[HYDRA-UMC-DOCS](https://github.com/JuanenRac/HYDRA-UMC-DOCS)** - Schwesterprojekt: das Dokumentationszentrum von HYDRA-UMC, einem unabhängigen Ökosystem, das Basis und Werkzeuge mit diesem teilt
* **[ARMOR-DOCS](https://github.com/JuanenRac/ARMOR-DOCS)** - Schwesterprojekt: das Dokumentationszentrum von A.R.M.O.R., dem Sicherheits-Ökosystem, ebenfalls unabhängig und auf derselben Basis
* **[JuanenRac](https://github.com/JuanenRac/JuanenRac)** - das Profil und das Status-Dashboard aller Ökosysteme

## 📚 Dokumentation

Weitere Informationen:

* [Fähigkeitenmatrix: was belegt ist und was nicht](docs/CAPABILITY_MATRIX.md)
* [Projektkatalog: Versionen und Arten der Repositories](docs/PROJECT_CATALOG.md)
* [CAN-Protokoll: drei Implementierungen einer Prosa-Spezifikation](docs/CAN_PROTOCOL_DUPLICATION.md)
* [Änderungsprotokoll dieses Repositorys](CHANGELOG.md)
* [Lizenz (GPL-3.0-or-later)](LICENSE)

## 🤝 Mitwirken und Community

* Führen Sie vor einem Pull Request `URTC_CI=1 python tools/ci_validate.py` aus: Es muss bestehen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md) und den [Verhaltenskodex](CODE_OF_CONDUCT.md).
* Das README gibt es in acht Sprachen: Eine Textänderung wird in allen acht Dateien vorgenommen, und die mit anderen Repositories geteilten Abschnitte schreibt `tools/readme_sections.py` von URTC-COMMON.
* Beschreiben Sie nichts als auf einer Platine funktionierend, was nur gebaut wurde.
* Melden Sie eine Schwachstelle privat: [SECURITY.md](SECURITY.md). Fragen, Ideen und Meldungen: electrohobby3d@gmail.com ([SUPPORT.md](SUPPORT.md)).
* Fragen, Ideen und Meldungen: electrohobby3d@gmail.com

## 👤 AUTOR

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 LIZENZ

Software: GPL-3.0-or-later - siehe [LICENSE](LICENSE). Dokumentation: CC BY-SA 4.0 - siehe [LICENSE.md](LICENSE.md).
