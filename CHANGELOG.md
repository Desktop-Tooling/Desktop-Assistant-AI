# Changelog

Notable functional changes to Desktop Assistant AI are listed here.

## 2026-12-07 — Standardized Updates & Diagnostics settings

- Integrated `devcentr-app-essentials` (`UpdatesDiagnosticsWidget`) into a tabbed PyQt5 `Settings` dialog (`General` + `Updates & Diagnostics`) with startup diagnostics logging, verified updates, redacted debug info copy/dump export, external log openers, and GitHub CI/Release workflows emitting `latest.json`.

## 2026-09-07 — Antora product documentation

- Added a continuously published Antora component for the Desktop Tooling docs hub.
- Added an honest prototype-status overview and setup entry point.
- Linked the public README to the new component.

Details: [Antora product documentation](changelog/2026-09-07%20-%20antora%20product%20documentation.md)

## 2025-08-15 — Voice and setup expansion

- Added Coqui TTS and supporting libraries for voice output.
- Consolidated installation and environment setup in `setup.ps1`.

## 2025-08-13 — PowerShell setup and user settings

- Replaced batch setup/run flows with PowerShell scripts and documented setup gotchas.
- Added user settings, audio-device selection, model-loading feedback, VAD integration, and improved screenshot handling.

## 2024-11-25 — Initial assistant

- Introduced the first desktop assistant prototype.
