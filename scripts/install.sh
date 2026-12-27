#!/usr/bin/env bash
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd -P)
agent=both
scope=
exclude=
project=.
with_agents=false
workflows=false
usage() {
    echo "Usage: $0 [--local PATH | --global] [--agent codex|claude|both] [--with-agents | skill ...]"
    echo "       $0 [--local PATH] --workflows [--with-agents [--agent codex|claude|both]]"
}
while (( $# )); do
    case "$1" in
        --workflows) workflows=true; shift ;;
        --with-agents) with_agents=true; shift ;;
        --local)
            [[ -z "$scope" && -n ${2:-} && $2 != --* ]] || { usage >&2; exit 1; }
            scope=local
            project=$2
            shift 2 ;;
        --global)
            [[ -z "$scope" ]] || { usage >&2; exit 1; }
            scope=global
            shift ;;
        --agent)
            [[ $# -ge 2 ]] || { usage >&2; exit 1; }
            agent=$2
            shift 2 ;;
        --help|-h) usage; exit 0 ;;
        -*) usage >&2; exit 1 ;;
        *) break ;;
    esac
done
case "$agent" in
    both) agents=(codex claude) ;;
    codex|claude) agents=("$agent") ;;
    *) usage >&2; exit 1 ;;
esac

if [[ "$workflows" == true && ( "$scope" == global || $# != 0 || ( "$with_agents" == false && "$agent" != both ) ) ]]; then
    usage >&2
    exit 1
fi

if [[ "$scope" == global ]]; then
    base=$HOME
else
    if ! base=$(git -C "$project" rev-parse --show-toplevel 2>/dev/null); then
        echo "Expected a Git working tree. Use --local PATH to select a repository." >&2
        exit 1
    fi
    exclude=$(git -C "$base" rev-parse --git-path info/exclude)
    [[ "$exclude" == /* ]] || exclude="$base/$exclude"
fi

install_workflows() {
    local destination="$base/.github/workflows" name source target
    local files=(toolkit-spec.yml toolkit-code.yml)
    if [[ -L "$base/.github" || -L "$destination" ]]; then
        echo "Refusing to install through a symlinked project directory: $destination" >&2
        exit 1
    fi
    for name in "${files[@]}"; do
        source="$root/automation/workflows/$name"
        target="$destination/$name"
        if [[ ! -f "$source" ]]; then
            echo "Missing workflow template: $source" >&2
            exit 1
        fi
        if [[ -L "$target" || ( -e "$target" && ! -f "$target" ) ]] ||
            { [[ -f "$target" ]] && ! cmp -s "$source" "$target"; }; then
            echo "Existing destination preserved: $target" >&2
            exit 1
        fi
        if git -C "$base" check-ignore -q ".github/workflows/$name"; then
            echo "Git ignores this workflow: $target" >&2
            exit 1
        fi
    done
    [[ "$1" == install ]] || return 0
    mkdir -p "$destination"
    for name in "${files[@]}"; do
        target="$destination/$name"
        [[ -f "$target" ]] && continue
        (set -C; cat "$root/automation/workflows/$name" > "$target")
        echo "Installed .github/workflows/$name"
    done
    echo "Review and commit the workflows. See $root/automation/README.md for GitHub setup."
}

if [[ "$workflows" == true && "$with_agents" == false ]]; then
    install_workflows install
    exit 0
fi

if [[ "$with_agents" == true && $# != 0 ]]; then
    echo "--with-agents requires the full skill set. Omit skill names." >&2
    exit 1
fi

if (( $# == 0 )); then
    for folder in "$root"/skills/*; do
        [[ -f "$folder/SKILL.md" ]] && set -- "$@" "${folder##*/}"
    done
fi

# Check every destination before creating files or links.
for phase in check install; do
    if [[ "$workflows" == true ]]; then
        install_workflows "$phase"
    fi
    for client in "${agents[@]}"; do
        if [[ "$with_agents" == true ]]; then
            python3 "$root/scripts/install-agents.py" "$phase" "$base" "$client" "$exclude"
        fi
        folder=.agents
        [[ "$client" == claude ]] && folder=.claude
        destination="$base/$folder/skills"
        if [[ "$scope" != global && ( -L "$base/$folder" || -L "$destination" ) ]]; then
            echo "Refusing to install through a symlinked project directory: $destination" >&2
            exit 1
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
            if [[ ( -e "$target" || -L "$target" ) && ! ( -L "$target" && "$target" -ef "$source_dir" ) ]]; then
                echo "Existing destination preserved: $target" >&2
                exit 1
            fi
            if [[ "$phase" == install ]]; then
                if [[ "$scope" != global ]]; then
                    pattern="/$folder/skills/$name"
                    if ! grep -Fxq "$pattern" "$exclude" 2>/dev/null; then
                        mkdir -p "$(dirname "$exclude")"
                        printf '\n%s\n' "$pattern" >> "$exclude"
                    fi
                fi
                [[ -L "$target" ]] && continue
                mkdir -p "$destination"
                ln -sn "$source_dir" "$target"
                echo "Installed $name for $client"
            fi
        done
    done
done
