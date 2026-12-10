# Agent notes

Game Mod Sync mirrors named game folders from a share onto a Windows PC. It skips a game that is not already installed locally.

Status: `main`. The published tag is `v1.0.0`. Later releases use `vMAJOR.MINOR.PATCH`.

## Read order

1. README.md
2. src/sync-game-mods.ps1
3. src/sync-game-mods.template.bat
4. CHANGELOG.md

## Layout

- `src/sync-game-mods.ps1` and `src/sync-game-mods.template.bat` stay side by side. The template calls `%~dp0sync-game-mods.ps1`.
- A packaged zip places those two files, `LICENSE`, and `README.md` at the zip root.
- `assets/branding/` holds this project's banner and the support graphic. Do not put those under `src/`.
- A packaged zip uses `packaging/README.md` as its `README.md`.

The `v1.0.0` zip is the original release file. Do not rebuild it. A later upload attaches those exact bytes to tag `v1.0.0`.

## Checks

Use directories created for the test. Pass `-LogFile` so the log is not written beside the script in this checkout.

Cover a file that is mirrored, a name matched by `-Exclude`, a game folder that is missing locally, a missing root, and a Robocopy exit of 8 or higher. A failed copy prints `[FAIL]` and the script exits 1.

## Rules

- The default copy is `/MIR`. It deletes local files that are not on the share.
- Do not move tag `v1.0.0`.
- New commits use the approved identity in the CodeAnthem repository standards.
- Do not commit secrets, local account names, or home-directory paths.
- Do not rewrite history.
- Workflows in `.github/workflows/` are not dispatched from an ordinary documentation edit.

## Approval

Ask the maintainer before a push that was not authorized, a tag, a release, a visibility change, a funding or banner change, a license change, a workflow dispatch, or a credential change.

## Current gaps

- The mirror was tested on local directories, not on an SMB share.
- The lines-of-code badge is produced by the workflow. The README does not link `loc.svg` until that file exists.
