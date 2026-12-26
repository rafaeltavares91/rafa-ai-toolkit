"""Render the shared roles as native, project or user scoped agent files."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
CLAUDE_SKILLS = {
    "planner": ["write-spec"],
    "developer": ["java-best-practices", "java-testing-guidelines"],
    "reviewer": ["verify-spec", "java-best-practices", "java-testing-guidelines"],
}


def render(client, role):
    source = ROOT / "agents" / f"{role}.md"
    description, body = source.read_text(encoding="utf-8").split("\n\n", 1)
    description = json.dumps(description[2:], ensure_ascii=False)
    if client == "codex":
        return (
            f'name = "{role}"\ndescription = {description}\n'
            f'developer_instructions = {json.dumps(body, ensure_ascii=False)}\n'
            '\n[features]\napps = false\nmemories = false\nrequest_permissions_tool = false\n'
        )

    tools = "Read, Glob, Grep, Bash"
    if role == "developer":
        tools += ", Edit, Write"
    mode = "default" if role == "developer" else "plan"
    return (
        f"---\nname: {role}\ndescription: {description}\ntools: {tools}\n"
        f"permissionMode: {mode}\nskills: {json.dumps(CLAUDE_SKILLS[role])}\n---\n\n{body}"
    )


def install(phase, base, client, exclude):
    folder = base / f".{client}" / "agents"
    suffix = "toml" if client == "codex" else "md"
    for directory in (folder.parent, folder):
        if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
            sys.exit(f"Unsafe agent directory: {directory}")
    for source in sorted((ROOT / "agents").glob("*.md")):
        role = source.stem
        target = folder / f"{role}.{suffix}"
        content = render(client, role)
        if target.is_symlink() or (target.exists() and (
                not target.is_file() or target.read_bytes() != content.encode())):
            sys.exit(f"Existing destination preserved: {target}")
        if phase == "check":
            continue
        if exclude:
            pattern = "/" + target.relative_to(base).as_posix()
            rules = Path(exclude)
            if not rules.exists() or pattern.encode() not in rules.read_bytes().splitlines():
                rules.parent.mkdir(parents=True, exist_ok=True)
                with rules.open("a") as stream:
                    stream.write(f"\n{pattern}\n")
        if not target.exists():
            folder.mkdir(parents=True, exist_ok=True)
            with target.open("x", encoding="utf-8") as stream:
                stream.write(content)
            print(f"Installed {role} for {client}")


if __name__ == "__main__":
    phase, base, client, exclude = sys.argv[1:]
    install(phase, Path(base), client, exclude)
