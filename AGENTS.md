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

The `v1.0.0` zip is the original release file. Do not rebuild or replace it.

## Release packaging

Use the same standard-library builder locally and in the manual draft release workflow:

```bash
python3 packaging/build_release_zip.py --tag vX.Y.Z --output-dir .
```

Use a fresh output directory on a filesystem supporting hard links (such as the WSL Linux filesystem). The builder checks the exact four members, CRC and source bytes, refuses symlinks and existing outputs, and produces a `.sha256` sidecar. The release job has `contents: write` for every step; only draft creation requires it. Checkout does not persist credentials. Validate the exact commit before dispatch; do not dispatch without maintainer approval.

## Workflow pins

| Workflow | Action | Pin |
| --- | --- | --- |
| All three | `actions/checkout` | `3d3c42e5aac5ba805825da76410c181273ba90b1` (v7.0.1) |
| `loc.yml` | `CodeAnthem/GHA-LoC-Badge` | `@v2` (reviewed v2.0.2, `d3cb8b04f50cbe45c6addea8b63b3174e2b26fb2` at review) |

Central review dated 2026-12-17: the maintainer accepted checkout v7.0.1's documented two runtime findings and 35 full-lockfile findings; this is not a clean audit. Recheck centrally when evidence is stale or the pin changes. LoC v2.0.2 passed its dependency audit with zero findings. Validate maintained workflows with actionlint and record the binary version and verified archive digest in review evidence.

## Checks

The PowerShell validation workflow uses the native parser without external modules; it is not a Windows runtime test. Use directories created for runtime tests. Pass `-LogFile` so the log is not written beside the script in this checkout.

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
- Windows PowerShell 5.1.19041.7417: native parser and all 13 disposable mirror-safety cases passed on 2026-12-17, including nested destination junctions.
- The destination preflight rejects reparse points, including those below a selected game. It adds a directory traversal before copying. Concurrent filesystem changes, aliased roots and server-side SMB redirection are not proven safe. Use trusted, stable paths.
