![Game Mod Sync mirrors selected game folders from a share onto a Windows PC](assets/branding/banner-github.webp)

![lines of code](/../images/loc.svg) ![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?logo=powershell&logoColor=white) ![Windows](https://img.shields.io/badge/Windows-0078D6?logo=windows&logoColor=white) [![License: MIT](https://img.shields.io/badge/license-MIT-yellow.svg)](./LICENSE)

Game Mod Sync mirrors a game folder only when that folder already exists both on the share and on this PC.

## Features

- Missing folders are skipped. A missing root stops the run.
- Temp files, logs, and a few Windows junk names are skipped unless the batch file sets its own list.
- The default copy is `robocopy /MIR`. Files on the PC that are not on the share are deleted.
- Several batch files can call the same script with different paths and game lists.

## Install from a release archive

Download [sync-game-mods-v1.0.0.zip](https://github.com/CodeAnthem/Game-Mod-Sync/releases/download/v1.0.0/sync-game-mods-v1.0.0.zip).

The archive places `sync-game-mods.ps1` and `sync-game-mods.template.bat` in the same folder, with `LICENSE` and its own README. Copy the template to another name in that folder, then edit the copy. The template calls `sync-game-mods.ps1` beside it.

## Install from this checkout

The script and the template are side by side in `src/`. Copy `src/sync-game-mods.ps1` and a renamed copy of `src/sync-game-mods.template.bat` into the folder you run. Leave the template in this repository unchanged.

## Run

Requires Windows 10 or later and `robocopy`.

Set the three values at the top of the copied batch file:

```bat
set "REMOTE_ROOT=\\server\share\Games"
set "LOCAL_ROOT=D:\Games"
set "GAMES=Game One,Game Two"
```

`/MIR` deletes local files that are not on the share. Read the switch comments in the template before changing `ROBO_ARGS`. The log is written next to the batch file you run.

## Versions and platforms

- Tested: Windows PowerShell 5.1 and `robocopy` against isolated directories. A mirror, an excluded file, a missing game folder, a missing root, and a failed copy were run for this tree.
- Supported: Windows 10 or later.
- Released tag: `v1.0.0`. That tag stays where it is. See [CHANGELOG.md](CHANGELOG.md).

## Documentation

| Document | Contents |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Rules for an agent editing this repository |
| [CHANGELOG.md](CHANGELOG.md) | Published and unreleased behavior |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to report a change |
| [packaging/README.md](packaging/README.md) | README placed in a release archive |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for reporting bugs and suggestions.

## Support

If you find Game Mod Sync useful, consider supporting its development.

<a href="https://www.paypal.com/donate/?hosted_button_id=EFU8CAGQCA362"><img src="assets/branding/support.svg" width="248" alt="Support my work"></a>

## License

MIT. See [LICENSE](LICENSE).
