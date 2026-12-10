# Game Mod Sync

This archive places `sync-game-mods.ps1` and `sync-game-mods.template.bat` in this folder.

## Install

Copy `sync-game-mods.template.bat` to another name in this same folder, then edit that copy. Leave the template unchanged if you keep a second copy of this archive.

Set `REMOTE_ROOT`, `LOCAL_ROOT`, and `GAMES` at the top of the copy. Each game name is one folder under both roots. The local folder must already exist.

Requires Windows 10 or later and `robocopy`.

The default copy is `robocopy /MIR`. Files on the PC that are not on the share are deleted.

Run the copied batch file. The log is written next to it.

## License

MIT. See [LICENSE](LICENSE).
