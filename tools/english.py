#!/usr/bin/env python3
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {"x": "urn:oasis:names:tc:xliff:document:1.2"}
ROOT = Path(__file__).resolve().parents[1]
ENGLISH = ROOT / "english.json"


def read_sources(path):
    sources = {}
    root = ET.parse(path).getroot()
    for file in root.findall("x:file", NS):
        table = sources.setdefault(file.get("original"), {})
        for unit in file.iter(f"{{{NS['x']}}}trans-unit"):
            table[unit.get("id")] = unit.find("x:source", NS).text or ""
    return sources


def load():
    return json.loads(ENGLISH.read_text(encoding="utf-8")) if ENGLISH.exists() else None


def english_for(reference, file, unit_id):
    table = reference.get(file, {})
    if unit_id in table:
        return table[unit_id]
    key, separator, form = unit_id.partition("|==|")
    if separator and form.startswith("plural."):
        return table.get(f"{key}|==|plural.other")
    return None


def main(paths):
    merged = {}
    for path in paths or sorted((ROOT / "languages").glob("*.xliff")):
        for file, units in read_sources(path).items():
            target = merged.setdefault(file, {})
            for unit_id, text in units.items():
                if target.setdefault(unit_id, text) != text:
                    print(f"{Path(path).name}: {file} › {unit_id}: English differs between language files", file=sys.stderr)
                    return 1
    ENGLISH.write_text(json.dumps(merged, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"english.json: {sum(len(u) for u in merged.values())} units")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
