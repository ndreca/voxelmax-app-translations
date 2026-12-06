#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from languages import LANGUAGES, native_name

ROOT = Path(__file__).resolve().parents[1]
NS = "{urn:oasis:names:tc:xliff:document:1.2}"


def git(*args):
    result = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def pack_version():
    sha = git("rev-parse", "--short", "HEAD")
    if not sha or git("status", "--porcelain"):
        return "local"
    return sha


def contributors(path):
    log = git("log", "--format=%an", "--", str(path.relative_to(ROOT)))
    if not log:
        return []
    return sorted(set(log.splitlines()), key=str.casefold)


def target_language(path):
    for file in ET.parse(path).getroot().iter(f"{NS}file"):
        return file.get("target-language")
    return None


def main():
    parser = argparse.ArgumentParser(description="Build dist/<code>.vmaxlang, a translation pack Voxel Max can preview.")
    parser.add_argument("code", help="language code, for example de or pl")
    parser.add_argument("--out", default=str(ROOT / "dist"), help="output folder (default: dist/)")
    args = parser.parse_args()
    code = args.code
    xliff = ROOT / "languages" / f"{code}.xliff"
    if not xliff.exists():
        sys.exit(f"languages/{code}.xliff does not exist.")
    if code not in LANGUAGES:
        sys.exit(f"Add {code} to tools/languages.py first.")
    if target_language(xliff) != code:
        sys.exit(f"languages/{code}.xliff has target-language {target_language(xliff)!r}, expected {code!r}.")
    source = json.loads((ROOT / "source.json").read_text(encoding="utf-8"))
    manifest = {
        "format": 1,
        "language": code,
        "name": native_name(code),
        "appVersion": source["appVersion"],
        "packVersion": pack_version(),
    }
    names = contributors(xliff)
    if names:
        manifest["contributors"] = names
    manifest["created"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pack = out / f"{code}.vmaxlang"
    entries = [
        ("manifest.json", (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")),
        (f"{code}.xliff", xliff.read_bytes()),
    ]
    with zipfile.ZipFile(pack, "w") as archive:
        for name, data in entries:
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    print(f"{pack}: {manifest['name']}, app {manifest['appVersion']}, pack {manifest['packVersion']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
