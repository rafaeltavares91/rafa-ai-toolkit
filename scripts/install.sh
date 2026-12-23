#!/usr/bin/env bash
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd -P)
agent=both
if [[ ${1:-} == --agent ]]; then
    agent=${2:-}
    [[ $# -ge 2 ]] && shift 2
fi
case "$agent" in
    both) agents=(codex claude) ;;
    codex|claude) agents=("$agent") ;;
    *) echo "Usage: $0 [--agent codex|claude|both] [skill ...]" >&2; exit 1 ;;
esac

if (( $# == 0 )); then
    for folder in "$root"/skills/*; do
        [[ -f "$folder/SKILL.md" ]] && set -- "$@" "${folder##*/}"
    done
fi

# Check every destination before creating any links.
for phase in check install; do
    for client in "${agents[@]}"; do
        destination="$HOME/.agents/skills"
        if [[ "$client" == claude ]]; then
            destination="$HOME/.claude/skills"
        fi
        for name in "$@"; do
            source_dir="$root/skills/$name"
            if [[ ! "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ || ! -f "$source_dir/SKILL.md" ]]; then
                echo "Unknown skill: $name" >&2
                exit 1
            fi
            if [[ "$client" == claude ]] && grep -Eq 'allow_implicit_invocation:[[:space:]]*false' "$source_dir/agents/openai.yaml"; then
                source_dir="$root/claude/$name"
                if ! grep -Eq '^disable-model-invocation:[[:space:]]*true$' "$source_dir/SKILL.md"; then
                    echo "Missing manual invocation policy for $name" >&2
                    exit 1
                fi
            fi
            target="$destination/$name"
            if [[ -L "$target" && "$target" -ef "$source_dir" ]]; then
                continue
            fi
            if [[ -e "$target" || -L "$target" ]]; then
                echo "Existing destination preserved: $target" >&2
                exit 1
            fi
            if [[ "$phase" == install ]]; then
                mkdir -p "$destination"
                ln -sn "$source_dir" "$target"
                echo "Installed $name for $client"
            fi
        done
    done
done
