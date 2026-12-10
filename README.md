# Game Mod Sync

Game Mod Sync mirrors selected game folders from a share onto this PC. A game folder is copied only when that folder already exists both on the share and on the PC.

## Features

- Missing folders are skipped. A missing root stops the run.
- Temp files, logs, and a few Windows junk names are skipped unless the batch file sets its own list.
- The default copy is `robocopy /MIR`. Files on the PC that are not on the share are deleted.
- Several batch files can call the same script with different paths and game lists.

## Quick start

Requires Windows 10 or later and `robocopy`.

1. Copy `src/sync-game-mods.ps1` and `src/sync-game-mods.template.bat` into the same folder. A release zip already places them side by side.
2. Optionally rename the template, for example to `sync-my-games.bat`. Leave the template in the repository unchanged.
3. Set the three values at the top of that copy:

```bat
set "REMOTE_ROOT=\\server\share\Games"
set "LOCAL_ROOT=D:\Games"
set "GAMES=Game One,Game Two"
```

4. Double-click the batch file. The log is written next to that batch file.

`/MIR` deletes local files that are not on the share. Read the switch comments in the template before changing `ROBO_ARGS`.

## Versions and platforms

- Tested: Windows PowerShell 5.1 and `robocopy` against isolated directories. A mirror, an excluded file, a missing game folder, a missing root, and a failed copy were run for this tree.
- Supported: Windows 10 or later.
- Released version: `v1.0.0`. That tag stays where it is. See [CHANGELOG.md](CHANGELOG.md).

## Documentation

| Document | Contents |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Rules for an agent editing this repository |
| [CHANGELOG.md](CHANGELOG.md) | Published and unreleased behavior |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to report a change |

## Support

If you find Game Mod Sync useful, consider supporting its development.

<a href="https://www.paypal.com/donate/?hosted_button_id=EFU8CAGQCA362"><img src="assets/branding/support.svg" width="248" alt="Support my work"></a>

## License

MIT. See [LICENSE](LICENSE).
