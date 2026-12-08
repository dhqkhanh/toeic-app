#!/usr/bin/env python3
"""Inventory TOEIC ZIP bundles and optionally extract them without overwriting."""

from __future__ import annotations

import argparse
import re
import stat
import sys
import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath


def year_for(path: Path) -> str:
    match = re.search(r"(?<!\d)(20\d{2})(?!\d)", path.stem)
    if not match:
        raise ValueError(f"Cannot determine a four-digit year from archive name: {path.name}")
    return match.group(1)


def safe_destination(root: Path, name: str) -> Path:
    posix = PurePosixPath(name)
    if posix.is_absolute() or any(part in ("..", "") for part in posix.parts):
        raise ValueError(f"Unsafe ZIP member path: {name!r}")
    dest = root.joinpath(*posix.parts)
    if not dest.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"ZIP member escapes destination: {name!r}")
    return dest


def members(archive: zipfile.ZipFile):
    for info in archive.infolist():
        if info.is_dir():
            continue
        mode = info.external_attr >> 16
        if stat.S_ISLNK(mode):
            raise ValueError(f"Symbolic links are not extracted: {info.filename!r}")
        yield info


def extract_members(archive: zipfile.ZipFile, destination: Path) -> list[Path]:
    extracted = []
    for info in members(archive):
        target = safe_destination(destination, info.filename)
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            raise FileExistsError(f"Refusing to overwrite existing file: {target}")
        with archive.open(info) as src, target.open("xb") as dst:
            while chunk := src.read(1024 * 1024):
                dst.write(chunk)
        extracted.append(target)
    return extracted


def report(archive_path: Path) -> None:
    with zipfile.ZipFile(archive_path) as archive:
        files = list(members(archive))
        counts = Counter(Path(info.filename).suffix.lower() or "[no extension]" for info in files)
        total = sum(info.file_size for info in files)
        print(f"{archive_path}: {len(files)} files, {total} uncompressed bytes")
        print("  extensions:", ", ".join(f"{key}={value}" for key, value in sorted(counts.items())))
        for info in files:
            print(f"  {info.file_size:>12}  {info.filename}")
            if Path(info.filename).suffix.lower() == ".zip":
                with archive.open(info) as stream, zipfile.ZipFile(stream) as nested:
                    nested_files = list(members(nested))
                    nested_counts = Counter(Path(item.filename).suffix.lower() or "[no extension]" for item in nested_files)
                    nested_total = sum(item.file_size for item in nested_files)
                    print(f"    nested: {len(nested_files)} files, {nested_total} uncompressed bytes; "
                          + ", ".join(f"{key}={value}" for key, value in sorted(nested_counts.items())))
                    for item in nested_files:
                        print(f"      {item.file_size:>12}  {item.filename}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("private-reference/originals"))
    parser.add_argument("--extract-to", type=Path, default=Path("private-reference/working"))
    parser.add_argument("--extract", action="store_true", help="Extract archives into <extract-to>/<year>/")
    parser.add_argument("--extract-nested", action="store_true", help="Also extract ZIP files found inside each archive")
    args = parser.parse_args()

    archives = sorted(args.root.rglob("*.zip"))
    if not archives:
        print(f"No ZIP archives found under {args.root}", file=sys.stderr)
        return 1
    try:
        for path in archives:
            report(path)
            if args.extract:
                destination = args.extract_to / year_for(path)
                destination.mkdir(parents=True, exist_ok=True)
                with zipfile.ZipFile(path) as archive:
                    extracted = extract_members(archive, destination)
                print(f"  extracted {len(extracted)} files to {destination}")
                if args.extract_nested:
                    for nested_path in [p for p in extracted if p.suffix.lower() == ".zip"]:
                        nested_destination = nested_path.parent / nested_path.stem
                        nested_destination.mkdir(parents=True, exist_ok=True)
                        with zipfile.ZipFile(nested_path) as nested:
                            nested_extracted = extract_members(nested, nested_destination)
                        print(f"  extracted nested {len(nested_extracted)} files to {nested_destination}")
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(f"archive inventory failed: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
