#!/usr/bin/env python3
import argparse
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from languages import LANGUAGES, english_name, native_name

ROOT = Path(__file__).resolve().parents[1]
NS = "{urn:oasis:names:tc:xliff:document:1.2}"
START = "<!-- languages:start -->"
END = "<!-- languages:end -->"


def percent(part, whole):
    return f"{math.floor(1000 * part / whole) / 10:.1f}%" if whole else "0.0%"


def counts(path):
    total = translated = signed_off = 0
    for unit in ET.parse(path).getroot().iter(f"{NS}trans-unit"):
        if not (unit.find(f"{NS}source").text or "").strip():
            continue
        total += 1
        target = unit.find(f"{NS}target")
        if target is not None and (target.text or "").strip():
            translated += 1
            if target.get("state") == "signed-off":
                signed_off += 1
    return total, translated, signed_off


def table():
    rows = []
    for path in sorted((ROOT / "languages").glob("*.xliff")):
        code = path.stem
        total, translated, signed_off = counts(path)
        known = code in LANGUAGES
        rows.append((-translated / total if total else 0, english_name(code) if known else code, native_name(code) if known else "", code, total, translated, signed_off))
    rows.sort()
    lines = [
        "| Language | Native name | File | Translated | Reviewed by a native speaker |",
        "| --- | --- | --- | ---: | ---: |",
    ]
    for _, name, native, code, total, translated, signed_off in rows:
        lines.append(f"| {name} | {native} | [`languages/{code}.xliff`](languages/{code}.xliff) | {percent(translated, total)} | {percent(signed_off, total)} |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Print how complete each language is, or update the table in README.md.")
    parser.add_argument("--write", action="store_true", help="replace the table between the markers in README.md")
    args = parser.parse_args()
    text = table()
    if not args.write:
        print(text)
        return 0
    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    if START not in content or END not in content:
        sys.exit(f"README.md needs the markers {START} and {END}.")
    head, rest = content.split(START, 1)
    _, tail = rest.split(END, 1)
    readme.write_text(f"{head}{START}\n{text}\n{END}{tail}", encoding="utf-8")
    print("README.md updated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
