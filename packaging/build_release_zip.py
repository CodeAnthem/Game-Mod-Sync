#!/usr/bin/env python3
"""Build and verify the four-member Game Mod Sync release archive."""

import argparse
import hashlib
import re
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEMBERS = {
    "LICENSE": "LICENSE",
    "README.md": "packaging/README.md",
    "sync-game-mods.ps1": "src/sync-game-mods.ps1",
    "sync-game-mods.template.bat": "src/sync-game-mods.template.bat",
}


def source_bytes():
    result = {}
    for member, relative in MEMBERS.items():
        path = ROOT / relative
        for component in (path, *path.parents):
            if component == ROOT:
                break
            if component.is_symlink():
                raise ValueError(f"Symbolic link refused: {relative}")
        if not path.is_file():
            raise ValueError(f"Missing source file: {relative}")
        result[member] = path.read_bytes()
    return result


def verify(path, sources):
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        if len(names) != len(sources) or set(names) != set(sources):
            raise ValueError("Archive member set differs from the expected set")
        if archive.testzip() is not None:
            raise ValueError("Archive CRC verification failed")
        for info in infos:
            if info.is_dir() or (info.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError(f"Non-regular archive member: {info.filename}")
            if archive.read(info) != sources[info.filename]:
                raise ValueError(f"Archive member differs from source: {info.filename}")


def build(tag, output):
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError("Tag must look like vMAJOR.MINOR.PATCH")
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"sync-game-mods-{tag}.zip"
    checksum = output / f"{archive.name}.sha256"
    if any(p.exists() or p.is_symlink() for p in (archive, checksum)):
        raise ValueError("Output already exists; use a fresh output directory")
    sources = source_bytes()
    promoted = []
    with tempfile.TemporaryDirectory(dir=output) as directory:
        stage = Path(directory) / archive.name
        sidecar = Path(directory) / checksum.name
        with zipfile.ZipFile(stage, "w", compression=zipfile.ZIP_DEFLATED) as package:
            for member, data in sources.items():
                package.writestr(member, data)
        verify(stage, sources)
        digest = hashlib.sha256(stage.read_bytes()).hexdigest()
        sidecar.write_bytes(f"{digest}  {archive.name}\n".encode("ascii"))
        try:
            # Promote validated files without overwriting any existing output.
            for temporary, final in ((stage, archive), (sidecar, checksum)):
                final.hardlink_to(temporary)
                promoted.append(final)
            verify(archive, sources)
            if checksum.read_bytes() != f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}\n".encode("ascii"):
                raise ValueError("Promoted checksum does not match")
        except BaseException:
            for final in promoted:
                final.unlink()
            raise
    print(f"Archive: {archive} ({len(sources)} members)")
    print(f"SHA-256: {digest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    args = parser.parse_args()
    try:
        build(args.tag, args.output_dir)
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        parser.exit(1, f"Packaging failed: {error}\n")


if __name__ == "__main__":
    main()
