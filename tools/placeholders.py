import json
import re
from pathlib import Path

CONVERSION = re.compile(r"%(?:(\d+)\$)?([-+ 0#']*)(\d+|\*)?(?:\.(\d+|\*))?(hh|h|ll|l|q|L|z|t|j)?([@dDiuUxXoOfFeEgGaAcCsSpn%])|%#@[A-Za-z0-9_]+@")
INTEGERS = {"d", "i", "u"}
DECIMALS = {"f", "g", "e"}
VECTORS = Path(__file__).resolve().with_name("placeholder_vectors.json")


def signature(text):
    arguments = {}
    variables = []
    following = 1
    explicit = implicit = False
    for match in CONVERSION.finditer(text):
        token = match.group(0)
        if token.startswith("%#@"):
            variables.append(token)
            continue
        position, flags, width, precision, length, kind = match.groups()
        length = length or ""
        if flags or width is not None:
            return None
        if kind == "%":
            if position or precision is not None or length:
                return None
            continue
        if kind == "@":
            allowed = not length and precision is None
        elif kind in INTEGERS:
            allowed = length in ("", "l", "ll") and precision is None
        elif kind in DECIMALS:
            allowed = not length and (precision is None or precision.isdigit())
        else:
            allowed = False
        if not allowed:
            return None
        if position is not None:
            if int(position) <= 0:
                return None
            explicit = True
            index = int(position)
        else:
            implicit = True
            index = following
            following += 1
        kind = length + kind
        if arguments.get(index, kind) != kind:
            return None
        arguments[index] = kind
    if explicit and implicit and arguments:
        return None
    return arguments, sorted(variables)


def placeholders_match(source, target):
    expected = signature(source)
    if expected is None:
        return True
    return signature(target) == expected


def self_test():
    failures = [v for v in json.loads(VECTORS.read_text(encoding="utf-8")) if placeholders_match(v["source"], v["target"]) != v["valid"]]
    for v in failures:
        print(f"placeholder rule disagrees with vector: {v['source']!r} -> {v['target']!r} ({v['why']})")
    return not failures
