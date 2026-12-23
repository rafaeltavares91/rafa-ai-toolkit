#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
validator="${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py"
if python3 -c 'import yaml' 2>/dev/null; then
    python_cmd=(python3)
elif command -v uv >/dev/null; then
    python_cmd=(uv run --no-project --with pyyaml python)
else
    echo "Install PyYAML for Python 3 or use uv." >&2
    exit 1
fi

if [[ -f "$validator" ]]; then
    for dir in skills/*/; do
        echo "$dir"
        "${python_cmd[@]}" "$validator" "$dir"
    done
else
    echo "Codex quick_validate.py unavailable. Running shared checks only."
fi

"${python_cmd[@]}" - <<'PY'
from pathlib import Path
import re
import yaml

def read_skill(folder):
    text = (folder / "SKILL.md").read_text()
    _, header, body = text.split("---\n", 2)
    meta = yaml.safe_load(header)
    if meta["name"] != folder.name or not meta["description"].strip() or not body.strip():
        raise SystemExit(f"Invalid skill: {folder}")
    for link in re.findall(r'\]\((references/[^)]+)\)', body):
        if not (folder / link).is_file():
            raise SystemExit(f"Missing reference: {folder / link}")
    return meta, body

manual = {"refine-skill"}
folders = {p.name: p for p in Path("skills").iterdir() if p.is_dir()}
for name in {"java-best-practices", "java-testing-guidelines"} | manual:
    if name not in folders:
        raise SystemExit(f"Missing skill: {name}")

for name, folder in folders.items():
    meta, body = read_skill(folder)
    config = yaml.safe_load((folder / "agents/openai.yaml").read_text())
    if config["policy"]["allow_implicit_invocation"] is not (name not in manual):
        raise SystemExit(f"Incorrect Codex invocation policy: {name}")
    if f"${name}" not in config["interface"]["default_prompt"]:
        raise SystemExit(f"Missing skill name in Codex prompt: {name}")
    wrapper = Path("claude") / name
    if wrapper.exists():
        claude, instructions = read_skill(wrapper)
        if instructions != body or claude["description"] != meta["description"]:
            raise SystemExit(f"Claude Code entry point differs from shared instructions: {name}")
    else:
        claude = meta
    if claude.get("disable-model-invocation", False) is not (name in manual) or claude.get("user-invocable", True) is not True:
        raise SystemExit(f"Incorrect Claude Code invocation policy: {name}")
print("Codex and Claude Code metadata and references are valid.")
PY
