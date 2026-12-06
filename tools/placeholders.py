import json
import re
from pathlib import Path

PLACEHOLDER = re.compile(r"%(?:\d+\$)?[-+0#]*\d*(?:\.\d+)?(?:lld|llu|ld|lu|hhd|d|i|u|x|X|f|g|e|@|s|c|%)|%#@[A-Za-z0-9_]+@")
SPECIFIER = re.compile(r"^%(?:(\d+)\$)?[-+0#]*\d*(?:\.\d+)?(.+)$")
VECTORS = Path(__file__).resolve().with_name("placeholder_vectors.json")


def signature(text):
    arguments = {}
    variables = []
    following = 1
    explicit = implicit = False
    for token in PLACEHOLDER.findall(text):
        if token == "%%":
            continue
        if token.startswith("%#@"):
            variables.append(token)
            continue
        match = SPECIFIER.match(token)
        if match.group(1) and int(match.group(1)) > 0:
            explicit = True
            index = int(match.group(1))
        else:
            implicit = True
            index = following
            following += 1
        kind = match.group(2)
        if arguments.get(index, kind) != kind:
            return None
        arguments[index] = kind
    if explicit and implicit and arguments:
        return None
    return arguments, sorted(variables)


def placeholders_match(source, target):
    a, b = signature(source), signature(target)
    return a is not None and b is not None and a == b


def self_test():
    failures = [v for v in json.loads(VECTORS.read_text(encoding="utf-8")) if placeholders_match(v["source"], v["target"]) != v["valid"]]
    for v in failures:
        print(f"placeholder rule disagrees with vector: {v['source']!r} -> {v['target']!r} ({v['why']})")
    return not failures
