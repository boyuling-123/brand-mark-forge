#!/usr/bin/env python3
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = root / "SKILL.md"
text = skill.read_text(encoding="utf-8")
match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
assert match, "SKILL.md must start with YAML frontmatter"
fields = {}
for line in match.group(1).splitlines():
    if not line.strip():
        continue
    key, value = line.split(":", 1)
    fields[key.strip()] = value.strip()
assert set(fields) == {"name", "description"}, "frontmatter must contain only name and description"
assert fields["name"] == root.name, "name must match repository folder"
assert re.fullmatch(r"[a-z0-9-]{1,63}", fields["name"]), "name must be lowercase hyphen-case"
assert len(fields["description"]) >= 80, "description should explain use cases"
assert (root / "references" / "examples.md").exists(), "missing references/examples.md"
assert (root / "agents" / "openai.yaml").exists(), "missing agents/openai.yaml"
print(f"OK: {fields['name']}")
