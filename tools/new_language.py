#!/usr/bin/env python3
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from languages import LANGUAGES, plural_categories

NS = "urn:oasis:names:tc:xliff:document:1.2"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
ROOT = Path(__file__).resolve().parents[1]
ET.register_namespace("", NS)


def q(tag):
    return f"{{{NS}}}{tag}"


def template_file():
    for path in sorted((ROOT / "languages").glob("*.xliff")):
        if "|==|plural.one" in path.read_text(encoding="utf-8"):
            return path
    sys.exit("No catalogue in languages/ has English plural.one forms to copy from.")


def new_unit(body, uid, source, notes):
    unit = ET.SubElement(body, q("trans-unit"), {"id": uid, XML_SPACE: "preserve"})
    ET.SubElement(unit, q("source")).text = source
    ET.SubElement(unit, q("target"), {"state": "new"}).text = ""
    for note in notes:
        ET.SubElement(unit, q("note")).text = note


def main():
    parser = argparse.ArgumentParser(description="Create languages/<code>.xliff with every English string and empty targets.")
    parser.add_argument("code", help="language code, for example pl or pt-PT")
    args = parser.parse_args()
    code = args.code
    if code not in LANGUAGES:
        sys.exit(f"Add {code} to tools/languages.py first: its English name, its own name and its plural categories.")
    out = ROOT / "languages" / f"{code}.xliff"
    if out.exists():
        sys.exit(f"{out.relative_to(ROOT)} already exists.")
    categories = plural_categories(code)
    source_root = ET.parse(template_file()).getroot()
    root = ET.Element(q("xliff"), {"version": "1.2"})
    count = 0
    for source_file in source_root.findall(q("file")):
        file = ET.SubElement(root, q("file"), {
            "original": source_file.get("original"),
            "source-language": "en",
            "target-language": code,
            "datatype": "plaintext",
        })
        body = ET.SubElement(file, q("body"))
        units = list(source_file.iter(q("trans-unit")))
        plurals = {}
        for unit in units:
            key, _, form = unit.get("id").partition("|==|")
            if form.startswith("plural."):
                plurals.setdefault(key, {})[form[len("plural."):]] = unit.find(q("source")).text or ""
        for unit in units:
            key, _, form = unit.get("id").partition("|==|")
            notes = [n.text or "" for n in unit.findall(q("note"))]
            if not form.startswith("plural."):
                new_unit(body, unit.get("id"), unit.find(q("source")).text or "", notes)
                count += 1
                continue
            forms = plurals.pop(key, None)
            if forms is None:
                continue
            for category in categories:
                english = forms["one"] if category == "one" and "one" in forms else forms.get("other", next(iter(forms.values())))
                new_unit(body, f"{key}|==|plural.{category}", english, notes)
                count += 1
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(out, encoding="utf-8", xml_declaration=True)
    print(f"{out.relative_to(ROOT)}: {count} strings, plural forms {', '.join(categories)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
