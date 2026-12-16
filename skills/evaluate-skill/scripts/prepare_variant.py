"""Snapshot a reviewed skill into a new directory or fingerprint its files."""

import argparse
import hashlib
import shutil
import stat
from pathlib import Path


def package_files(directory):
    for path in sorted(directory.iterdir()):
        if path.name in {".git", "__pycache__"} or path.suffix == ".pyc":
            continue
        info = path.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"refusing linked path: {path}")
        if stat.S_ISDIR(info.st_mode):
            yield from package_files(path)
        elif stat.S_ISREG(info.st_mode):
            yield path
        else:
            raise ValueError(f"unsupported file: {path}")


def fingerprint(root):
    digest = hashlib.sha256()
    for path in package_files(root):
        digest.update(path.relative_to(root).as_posix().encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def prepare(source, destination):
    source = source.resolve(strict=True)
    if not (source / "SKILL.md").is_file():
        raise ValueError("source must contain SKILL.md")
    original = fingerprint(source)
    if destination is None:
        return original
    destination = destination.resolve()
    if destination.is_relative_to(source):
        raise ValueError("destination must be outside the source skill")
    destination.mkdir(parents=True, exist_ok=False)
    for path in package_files(source):
        copy = destination / path.relative_to(source)
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, copy)
    if fingerprint(destination) != original:
        raise ValueError("copy differs from source snapshot, discard this variant")
    return original


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path, nargs="?")
    parser.add_argument("--fingerprint", action="store_true")
    args = parser.parse_args()
    if args.fingerprint == (args.destination is not None):
        parser.error("provide either a new destination or --fingerprint")
    try:
        print(prepare(args.source, args.destination))
    except (OSError, ValueError) as error:
        parser.error(str(error))
