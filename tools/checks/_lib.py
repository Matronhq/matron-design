"""Shared helpers for the checks. Python standard library only."""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
THEMES = ("light", "dark")
TARGETS = ("web", "apple")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def tracked_files():
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"], capture_output=True, text=True, check=True).stdout
    return [p for p in out.split("\0") if p]


class Report:
    def __init__(self, name):
        self.name, self.errors, self.notes = name, [], []

    def error(self, msg):
        self.errors.append(msg)

    def note(self, msg):
        self.notes.append(msg)

    def finish(self):
        for n in self.notes:
            print(f"{self.name}: note: {n}")
        for e in self.errors:
            print(f"{self.name}: FAIL: {e}")
        if self.errors:
            print(f"{self.name}: {len(self.errors)} problem(s)")
            return 1
        print(f"{self.name}: ok")
        return 0


# ---- a small JSON Schema subset validator (type, enum, const, pattern, required,
# properties, patternProperties, additionalProperties, items, minimum, minItems,
# minLength, oneOf, anyOf, local $ref) ----
_TYPES = {"string": str, "boolean": bool, "array": list, "object": dict, "null": type(None)}


def _is_type(v, t):
    if t == "number":
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    if t == "integer":
        return isinstance(v, int) and not isinstance(v, bool)
    return isinstance(v, _TYPES[t])


def validate(inst, schema, root=None, path="$"):
    """Return a list of 'path: message' problems."""
    root = root or schema
    errs = []
    if "$ref" in schema:
        node = root
        for part in schema["$ref"].lstrip("#/").split("/"):
            node = node[part]
        return validate(inst, node, root, path)
    if "type" in schema:
        ts = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(_is_type(inst, t) for t in ts):
            return [f"{path}: expected {'|'.join(ts)}, got {type(inst).__name__}"]
    if "const" in schema and inst != schema["const"]:
        errs.append(f"{path}: expected {schema['const']!r}")
    if "enum" in schema and inst not in schema["enum"]:
        errs.append(f"{path}: {inst!r} not one of {schema['enum']}")
    if isinstance(inst, str):
        if "pattern" in schema and not re.search(schema["pattern"], inst):
            errs.append(f"{path}: {inst!r} does not match {schema['pattern']}")
        if "minLength" in schema and len(inst) < schema["minLength"]:
            errs.append(f"{path}: shorter than {schema['minLength']}")
    if isinstance(inst, (int, float)) and not isinstance(inst, bool):
        if "minimum" in schema and inst < schema["minimum"]:
            errs.append(f"{path}: {inst} below {schema['minimum']}")
    if isinstance(inst, list):
        if "minItems" in schema and len(inst) < schema["minItems"]:
            errs.append(f"{path}: fewer than {schema['minItems']} items")
        if "items" in schema:
            for i, x in enumerate(inst):
                errs += validate(x, schema["items"], root, f"{path}[{i}]")
    if isinstance(inst, dict):
        for k in schema.get("required", []):
            if k not in inst:
                errs.append(f"{path}: missing required key {k!r}")
        props, pats = schema.get("properties", {}), schema.get("patternProperties", {})
        for k, v in inst.items():
            matched = False
            if k in props:
                matched = True
                errs += validate(v, props[k], root, f"{path}.{k}")
            for pat, sub in pats.items():
                if re.search(pat, k):
                    matched = True
                    errs += validate(v, sub, root, f"{path}.{k}")
            if not matched:
                ap = schema.get("additionalProperties", True)
                if ap is False:
                    errs.append(f"{path}: unknown key {k!r}")
                elif isinstance(ap, dict):
                    errs += validate(v, ap, root, f"{path}.{k}")
    if "oneOf" in schema:
        ok = [s for s in schema["oneOf"] if not validate(inst, s, root, path)]
        if len(ok) != 1:
            errs.append(f"{path}: must match exactly one alternative, matches {len(ok)}")
    if "anyOf" in schema and not any(not validate(inst, s, root, path) for s in schema["anyOf"]):
        errs.append(f"{path}: matches none of the alternatives")
    return errs


# ---- colour and contrast ----
def parse_color(c):
    """-> (r, g, b, a) with 0..255 channels and 0..1 alpha."""
    m = re.fullmatch(r"#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})?", c)
    if m:
        a = int(m.group(4), 16) / 255 if m.group(4) else 1.0
        return int(m.group(1), 16), int(m.group(2), 16), int(m.group(3), 16), a
    m = re.fullmatch(r"rgba\((\d+),(\d+),(\d+),([0-9.]+)\)", c.replace(" ", ""))
    if m:
        return int(m.group(1)), int(m.group(2)), int(m.group(3)), float(m.group(4))
    raise ValueError("unparseable colour " + c)


def over(fg, bg):
    """Composite fg (with alpha) over an opaque bg."""
    r, g, b, a = fg
    return (round(r * a + bg[0] * (1 - a)), round(g * a + bg[1] * (1 - a)), round(b * a + bg[2] * (1 - a)))


def luminance(rgb):
    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(x) for x in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    """WCAG contrast ratio of two (r,g,b[,a]) colours; fg alpha composites over bg."""
    bgo = bg[:3]
    fgo = over(fg, bgo) if len(fg) == 4 and fg[3] < 1 else fg[:3]
    l1, l2 = luminance(fgo), luminance(bgo)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def role_colors(tokens, look, target=None):
    """{role: {theme: (r,g,b,a)}} for one look; `current` needs a target and skips TODO and n/a."""
    out = {}
    for name, e in tokens["colors"].items():
        src = e["new"] if look == "new" else e["current"][target]
        if not isinstance(src, dict):
            continue
        if any(src[t] in ("TODO", "n/a") for t in THEMES):
            continue
        out[name] = {t: parse_color(src[t]) for t in THEMES}
    return out
