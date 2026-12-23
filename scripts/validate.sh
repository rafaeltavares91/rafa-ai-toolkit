#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
validator="${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py"
if [[ ! -f "$validator" ]]; then
    echo "Validador do skill-creator ausente: $validator" >&2
    exit 1
fi
if python3 -c 'import yaml' 2>/dev/null; then
    python_cmd=(python3)
elif command -v uv >/dev/null; then
    python_cmd=(uv run --no-project --with pyyaml python)
else
    echo "Instale PyYAML para python3 ou use uv." >&2
    exit 1
fi

for dir in skills/*/; do
    echo "$dir"
    "${python_cmd[@]}" "$validator" "$dir"
done

"${python_cmd[@]}" - <<'PY'
from pathlib import Path
import re
import yaml

manual = {"refine-skill"}
folders = {p.name: p for p in Path("skills").iterdir() if p.is_dir()}
for name in {"java-best-practices", "java-testing-guidelines"} | manual:
    if name not in folders:
        raise SystemExit(f"Skill ausente: {name}")

for name, folder in folders.items():
    content = (folder / "SKILL.md").read_text()
    meta = yaml.safe_load(content.split("---\n", 2)[1])
    config = yaml.safe_load((folder / "agents/openai.yaml").read_text())
    if meta["name"] != name or not meta["description"].strip():
        raise SystemExit(f"Nome ou descrição inválida: {name}")
    if config["policy"]["allow_implicit_invocation"] is not (name not in manual):
        raise SystemExit(f"Política de invocação incorreta: {name}")
    if f"${name}" not in config["interface"]["default_prompt"]:
        raise SystemExit(f"Prompt sem referência à skill: {name}")
    for link in re.findall(r'\]\((references/[^)]+)\)', content):
        if not (folder / link).is_file():
            raise SystemExit(f"Referência ausente: {folder / link}")
print("Metadados e referências válidos.")
PY
