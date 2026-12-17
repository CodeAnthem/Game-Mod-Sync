# Changelog

## [Unreleased]

- The script and template live in `src/`. A packaged zip still places them side by side.
- Update reviewed workflow action pins, add native PowerShell syntax validation, and make draft release packaging locally reproducible with exact member and checksum verification.

- Reject unsafe root paths and ambiguous game names; refuse selected directory reparse points and nested destination reparse points before mirroring. Preserve junction exclusion for custom Robocopy switches.

## [1.0.0]

- First release. Mirrors named game folders that already exist on this PC.

Published tags are immutable. `v1.0.0` is the published tag for 1.0.0.
