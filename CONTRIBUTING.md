# Contributing

Official changes are made by the maintainer, @CodeAnthem.

Bugs and suggestions may be opened as issues when issues are enabled. Do not include secrets, credentials, or private identifiers.

Pull requests are not the path for official code unless the maintainer has said so for this repository. The license still governs what a reader may do with a copy.

## Checks

Use directories you created for the test. Do not point the sync at a real share or a real games folder.

Run `src/sync-game-mods.ps1` with `-RemoteRoot`, `-LocalRoot`, `-Games`, and `-LogFile` set to those directories. A successful game prints `[OK]`. A missing game prints `[SKIP]`. A failed Robocopy prints `[FAIL]` and the script exits 1.
