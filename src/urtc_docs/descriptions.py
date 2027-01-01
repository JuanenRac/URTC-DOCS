# =============================================================================
# URTC-DOCS - src/urtc_docs/descriptions.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""One sober sentence per repository, for the generated project catalogue.

Each sentence says what the repository's own manifest and README say it does,
without the claims that only hardware could prove. A repository missing from
this table still appears in the catalogue (with the start of the notes of its
manifest) and the structure check of the nightly run reports it.
"""
from __future__ import annotations

DESCRIPTIONS: dict[str, str] = {
    "URTC": "Firmware of the tool-head board (STM32F303, 25 tool profiles, CAN bootloader) and the CAN protocol reference; tried on a bench, and of the hot heads only the soldering iron.",
    "URTC-COMMON": "The CAN protocol as data: a specification with generated C, TypeScript and Python code, conformance vectors and Python transports; the firmware and the programs carry locked copies of parts of it.",
    "URTC-DEVTOOLS": "The shared repository tools of the family (README and documentation checks, picture generators, version bumper) as one versioned set with a lock file that every repository of the family carries.",
    "URTC-DOCS": "Architecture, interfaces, security baseline, capability matrix and generated project catalogue of the ecosystem, plus the tools that compare all repositories.",
    "URTC-FLASHER": "Desktop tool that updates the board firmware over CAN or SWD/JTAG with signed images; tried on a bench, later changes against a simulated bootloader only.",
    "URTC-GATEWAY": "Gateway in front of the CAN bus: allowed identifiers, payload check, rate limit and session key, each switchable; tried on a bench, later changes on the host only.",
    "URTC-SMART-RACK": "Hardware-independent C logic and rack command protocol for a tool rack with pre-heating and lifecycle tracking; no board exists yet.",
    "URTC-TESTER": "Desktop CAN-bus tester with the controls and telemetry of each tool profile; tried on a bench, later changes against fake transports only.",
    "URTC-UPDATER": "Finds the ecosystem repositories on a machine from their manifests and installs or updates them after an explicit confirmation.",
    "URTC-VISION-TOOL": "Sensor-frame protocol in C and a Python thermal/RGB companion for an inspection tool head; no board or camera has been used yet.",
    "URTC-WEB-STUDIO": "Browser app that flashes and tests the board over Web Serial; flashing and tool control tried on a bench, later changes and other panels not.",
}
