#!/usr/bin/env bash
set -euo pipefail

root=$(cd "$(dirname "$0")/../skills" && pwd -P)
destination="$HOME/.agents/skills"

if (( $# == 0 )); then
    for source_dir in "$root"/*; do
        [[ -f "$source_dir/SKILL.md" ]] && set -- "$@" "${source_dir##*/}"
    done
fi

for name in "$@"; do
    if [[ ! "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ || ! -f "$root/$name/SKILL.md" ]]; then
        echo "Skill desconhecida: $name" >&2
        exit 1
    fi
    target="$destination/$name"
    if [[ -L "$target" && "$target" -ef "$root/$name" ]]; then
        continue
    fi
    if [[ -e "$target" || -L "$target" ]]; then
        echo "Destino ocupado, preservado: $target" >&2
        exit 1
    fi
done

mkdir -p "$destination"
for name in "$@"; do
    target="$destination/$name"
    if [[ -L "$target" && "$target" -ef "$root/$name" ]]; then
        echo "Já instalada: $name"
    else
        ln -sn "$root/$name" "$target"
        echo "Instalada: $name"
    fi
done
