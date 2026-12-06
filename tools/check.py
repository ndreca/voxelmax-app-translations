#!/usr/bin/env python3
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from english import english_for, load as load_english
from placeholders import placeholders_match, self_test

NS = {"x": "urn:oasis:names:tc:xliff:document:1.2"}
MARKUP = re.compile(r"</?[a-z]+>")
PROTECTED = ["Voxel Max", "Foundry", "MagicaVoxel", "Qubicle", "VoxEdit", "Blockbench", "VMAX", "VOX", "GLTF", "GLB", "OBJ", "FBX", "STL", "USDZ", "DAE", "SCNZ", "PNG", "MP4", "iCloud", "Apple Pencil"]
CEDILLA = re.compile("[şţŞŢ]")


def check(source, target, lang, english=None):
    problems = []
    if not placeholders_match(source if english is None else english, target):
        problems.append("placeholders differ from the English")
    if sorted(MARKUP.findall(source)) != sorted(MARKUP.findall(target)):
        problems.append("markup tags differ from the English")
    if source.count("\n") != target.count("\n"):
        problems.append("line breaks differ from the English")
    for name in PROTECTED:
        if re.search(rf"(?<![A-Za-z]){re.escape(name)}(?![A-Za-z])", source) and name not in target:
            problems.append(f"'{name}' must stay as it is")
    if source.endswith("…") and not target.endswith("…"):
        problems.append("must end with the ellipsis character …")
    if "..." in target and "..." not in source:
        problems.append("use the ellipsis character … instead of three dots")
    if lang == "ro" and CEDILLA.search(target):
        problems.append("use comma-below ș and ț, not cedilla ş and ţ")
    return problems


def warnings(source, target):
    if len(source) <= 24 and "\n" not in source and len(target) > max(12, int(len(source) * 2.2)):
        return [f"long for a button or menu title ({len(target)} characters for {len(source)} in English); check it on screen"]
    return []


def main(paths):
    if not self_test():
        return 1
    failures = 0
    notes = 0
    reference = load_english()
    files = [Path(p) for p in paths] or sorted(Path(__file__).resolve().parents[1].joinpath("languages").glob("*.xliff"))
    for path in files:
        root = ET.parse(path).getroot()
        for file in root.findall("x:file", NS):
            lang = file.get("target-language")
            for unit in file.iter(f"{{{NS['x']}}}trans-unit"):
                source = unit.find("x:source", NS).text or ""
                target_node = unit.find("x:target", NS)
                target = target_node.text if target_node is not None else None
                english = None
                if reference is not None:
                    english = english_for(reference, file.get("original"), unit.get("id"))
                    if english is None:
                        failures += 1
                        print(f"{path.name}: {file.get('original')} › {unit.get('id')}: not a string in the app; remove this unit")
                        continue
                    if source != english and "|==|plural." not in unit.get("id"):
                        failures += 1
                        print(f"{path.name}: {file.get('original')} › {unit.get('id')}: the English <source> was changed; keep it as exported")
                        continue
                if not target:
                    continue
                for problem in check(source, target, lang, english):
                    failures += 1
                    print(f"{path.name}: {file.get('original')} › {unit.get('id')}: {problem}")
                for warning in warnings(source, target):
                    notes += 1
                    print(f"note {path.name}: {file.get('original')} › {unit.get('id')}: {warning}")
    print(f"{failures} problems, {notes} notes")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
