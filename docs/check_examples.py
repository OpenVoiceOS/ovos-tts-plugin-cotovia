#!/usr/bin/env python3
"""Compare the tables and examples of the docs with the source, without an import of the package."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEADERS = "pt-PT pt-BR es-CO fr-FR it-IT de-DE nl-NL da-DK kab hi-IN bn-IN mwr".split()

errors = []
compared = []


def check(name, got, want):
    compared.append(name)
    if got != want:
        errors.append(f"{name}: docs {got!r}, source {want!r}")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def table(page, first_header):
    """Rows of the table whose first header cell is `first_header`, with backticks removed."""
    rows, inside = [], False
    for line in read(page).splitlines():
        cells = [c.strip().replace("`", "") for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[0] == first_header:
            inside = True
        elif inside and not set(cells[0]) <= {"-"}:
            rows.append(cells)
    return rows


def blocks(page, lang):
    return re.findall(rf"^```{lang}\n(.*?)^```", read(page), re.S | re.M)


# source facts
tree = ast.parse(read("ovos_tts_plugin_cotovia/__init__.py"))
defaults = {}
for node in ast.walk(tree):
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "get"
            and ast.unparse(node.func.value) == "self.config"):
        key = node.args[0].value
        defaults[key] = node.args[1].value if len(node.args) > 1 else None
for node in ast.walk(tree):
    if isinstance(node, ast.BoolOp) and isinstance(node.values[-1], ast.Constant):
        first = ast.unparse(node.values[0])
        if first == "self.config.get('data_path')":
            defaults["data_path"] = node.values[-1].value

cls = next(n for n in tree.body if isinstance(n, ast.ClassDef))
methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}
get_tts_args = [a.arg for a in methods["get_tts"].args.args[1:]]
accepted = {tuple(e.value for e in n.comparators[0].elts)
            for n in ast.walk(cls)
            if isinstance(n, ast.Compare) and isinstance(n.ops[0], ast.NotIn)
            and isinstance(n.comparators[0], ast.List)}
assert len(accepted) == 1, f"the two language lists differ: {accepted}"
accepted = set(accepted.pop())

voice_list = next(n.value for n in tree.body if isinstance(n, ast.Assign)
                  and ast.unparse(n.targets[0]) == "CotoviaTTSPluginConfig")
advertised = [e.value for e in voice_list.generators[0].iter.elts]
genders = {}
for entry in voice_list.value.elts:
    fields = dict(zip((k.value for k in entry.keys), entry.values))
    meta = dict(zip((k.value for k in fields["meta"].keys), fields["meta"].values))
    genders[fields["voice"].value] = meta["gender"].value

project = tomllib.loads(read("pyproject.toml"))["project"]
module = next(iter(project["entry-points"]["opm.tts"]))

# configuration keys and defaults
keys = sorted({"lang", "voice", *defaults})
for page in ("README.md", "docs/configuration.md"):
    rows = {r[0]: r[1] for r in table(page, "Key")}
    check(f"{page} keys", sorted(rows), keys)
    for key, value in defaults.items():
        if value is not None:
            check(f"{page} default of {key}", rows.get(key), str(value))

check("docs/configuration.md get_tts arguments",
      [r[0] for r in table("docs/configuration.md", "Argument")], get_tts_args[2:])
signature = "get_tts(" + ", ".join(get_tts_args[:2] + [f"{a}=None" for a in get_tts_args[2:]]) + ")"
check("docs/python.md get_tts signature", signature in read("docs/python.md"), True)

# configuration and Python examples
for page in ("README.md", "docs/configuration.md"):
    for block in blocks(page, "json"):
        tts = json.loads(block)["tts"]
        check(f"{page} module name", tts["module"], module)
        check(f"{page} unknown keys in JSON", sorted(set(tts[module]) - set(keys)), [])
for page in ("README.md", "docs/python.md"):
    for block in blocks(page, "python"):
        for node in ast.walk(ast.parse(block)):
            if isinstance(node, ast.ImportFrom):
                check(f"{page} import", (node.module, node.names[0].name), ("ovos_tts_plugin_cotovia", cls.name))
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                check(f"{page} method", node.func.attr in methods, True)
                check(f"{page} unknown arguments", sorted({k.arg for k in node.keywords} - set(get_tts_args)), [])
            elif isinstance(node, ast.Dict):
                check(f"{page} unknown keys", sorted({k.value for k in node.keys} - set(keys)), [])

# voices and languages
rows = table("docs/voices.md", "Voice")
check("docs/voices.md voice list",
      {r[0]: r[1] for r in rows if r[2] == "yes"}, genders)
for tag in advertised:
    check(f"docs/voices.md advertised tag {tag}", f"`{tag}`" in read("docs/voices.md"), True)
rows = table("docs/voices.md", "Tag")
check("docs/voices.md leader order", [r[0] for r in rows[:len(LEADERS)]], LEADERS)
for tag, works, passed in rows:
    base = tag.split("-")[0]
    check(f"docs/voices.md {tag}", (works, passed), ("yes", base) if base in accepted else ("no", ""))

# Docker
docker = read("Dockerfile")
args = dict(re.findall(r"^ARG (\w+)=(\S+)", docker, re.M))
check("docs/server.md build arguments",
      {r[0]: r[1] for r in table("docs/server.md", "Build argument")}, args)
port = re.search(r"^EXPOSE (\d+)", docker, re.M).group(1)
check("docs/server.md port", f"-p {port}:{port}" in read("docs/server.md"), True)
image_debs = sorted(set(re.findall(r"cotovia[\w-]*_0\.5_\w+\.deb", docker)))
check("docs/server.md image packages",
      sorted(re.findall(r"^- `(\S+\.deb)`", read("docs/server.md"), re.M)), image_debs)
documented_debs = {r[0] for r in table("docs/install-cotovia.md", "Package")}
check("docs/install-cotovia.md holds the image packages", sorted(set(image_debs) - documented_debs), [])

print(f"compared {len(compared)} facts, {len(errors)} differences")
for error in errors:
    print(error)
sys.exit(1 if errors else 0)
