from __future__ import annotations

import base64
import io
import re
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PARTS = ROOT / "bundle_parts"
ARCHIVE = ROOT / "Topic10_Research_Agents_Complete.tar.xz"
DEST = ROOT


def safe_extract(archive: tarfile.TarFile, destination: Path) -> None:
    base = destination.resolve()
    members = archive.getmembers()
    for member in members:
        target = (destination / member.name).resolve()
        if target != base and base not in target.parents:
            raise RuntimeError(f"Unsafe archive path rejected: {member.name}")
        if member.issym() or member.islnk():
            raise RuntimeError(f"Links are not accepted in source bundle: {member.name}")
    archive.extractall(destination, members=members)


def main() -> None:
    if not PARTS.exists():
        raise SystemExit("bundle_parts/ is missing.")
    files = sorted(PARTS.glob("part_*.txt"), key=lambda p: int(re.search(r"(\d+)", p.stem).group(1)))
    if not files:
        raise SystemExit("No bundle parts found.")
    encoded = "".join(p.read_text(encoding="ascii").strip() for p in files)
    raw = base64.b64decode(encoded, validate=True)
    ARCHIVE.write_bytes(raw)
    with tarfile.open(ARCHIVE, mode="r:xz") as tar:
        safe_extract(tar, DEST)
    print(f"Restored Topic10_Research_Agents from {len(files)} bundle parts ({len(raw):,} bytes).")
    print(f"Project directory: {DEST / 'Topic10_Research_Agents'}")


if __name__ == "__main__":
    main()
