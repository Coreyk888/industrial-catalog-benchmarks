#!/usr/bin/env python3
"""Download and verify synthetic BMEcat 2005 & DATANORM 4/5 benchmark artifacts.

Python 3.9+ standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

BASE_URL = "https://pimboard.com/benchmarks"
UNDEFINED_CP1252 = {0x81, 0x8D, 0x8F, 0x90, 0x9D}


def detect_cp1252_undefined_bytes(raw: bytes) -> list[int]:
    """Return sorted unique byte values in raw that are undefined in Windows-1252."""
    return sorted({b for b in raw if b in UNDEFINED_CP1252})


def count_ooxml_formula_tags(xlsx_path: str | Path) -> int:
    """Count OOXML <f> formula elements across all worksheet XML files in an XLSX."""
    total = 0
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        for name in zf.namelist():
            if name.startswith("xl/worksheets/") and name.endswith(".xml"):
                root = ET.fromstring(zf.read(name))
                for elem in root.iter():
                    if elem.tag == "f" or elem.tag.endswith("}f"):
                        total += 1
    return total


def parse_sha256sums(manifest_path: Path) -> list[tuple[str, str]]:
    """Parse (sha256_hex, rel_path) entries from SHA256SUMS.txt."""
    entries: list[tuple[str, str]] = []
    for raw_line in manifest_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            raise ValueError(f"Malformed SHA256SUMS line: {raw_line!r}")
        entries.append((parts[0].lower(), parts[1].strip()))
    return entries


def verify_all(manifest_path: Path, out_dir: Path, base_url: str = BASE_URL) -> int:
    entries = parse_sha256sums(manifest_path)
    failures = 0
    for expected_sha, rel_path in entries:
        url = f"{base_url.rstrip('/')}/{rel_path}"
        dest = out_dir / rel_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                data = resp.read()
        except Exception as exc:
            print(f"FAIL {rel_path}: download error ({exc})")
            failures += 1
            continue
        dest.write_bytes(data)
        actual_sha = hashlib.sha256(data).hexdigest().lower()
        if actual_sha != expected_sha:
            print(f"FAIL {rel_path}: expected {expected_sha}, got {actual_sha}")
            failures += 1
        else:
            print(f"OK   {rel_path} ({len(data)} bytes)")
    print(f"Verified {len(entries) - failures}/{len(entries)} artifacts.")
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Pimboard industrial catalog benchmarks.")
    parser.add_argument("--manifest", type=Path, default=Path("SHA256SUMS.txt"))
    parser.add_argument("--out-dir", type=Path, default=Path("downloaded_benchmarks"))
    parser.add_argument("--base-url", default=BASE_URL)
    args = parser.parse_args()
    return verify_all(args.manifest, args.out_dir, args.base_url)


if __name__ == "__main__":
    sys.exit(main())
