"""Copy selected workflows and optional agent configurations into a chosen scope."""
import argparse
from pathlib import Path
import shutil
import tomllib

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"


def agent_text(path, profile):
    text = path.read_text(encoding="utf-8")
    config = tomllib.loads(text)
    if profile == "routine":
        effort = config["model_reasoning_effort"]
        reduced = {"max": "xhigh", "xhigh": "high"}.get(effort, effort)
        text = text.replace(f'model_reasoning_effort = "{effort}"',
                            f'model_reasoning_effort = "{reduced}"')
        if config["name"] == "tcs_copy_editor":
            text = text.replace('model = "gpt-6.3-astra"', 'model = "gpt-6.2-sol"')
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    where = parser.add_mutually_exclusive_group(required=True)
    where.add_argument("--project", type=Path, help="existing manuscript directory")
    where.add_argument("--user", action="store_true", help="install for this user")
    parser.add_argument("--profile", choices=("research", "routine"),
                        help="also install custom agents (requires all skills)")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("skills", nargs="*", help="skill folder names, default all")
    args = parser.parse_args()
    base = (args.project or Path.home()).expanduser().resolve()
    if not base.is_dir():
        parser.error(f"directory does not exist: {base}")
    choices = {p.name for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()}
    selected = set(args.skills) or choices
    if selected - choices:
        parser.error("choose from " + ", ".join(sorted(choices)))
    if args.profile and selected != choices:
        parser.error("agent profiles require the full collection")
    plan = []
    for name in sorted(selected):
        src = SKILLS / name
        dest = base / ".agents" / "skills" / name
        if dest.resolve().is_relative_to(src.resolve()):
            parser.error(f"cannot install inside the source skill: {dest}")
        plan.append((src, dest, None))
    if args.profile:
        for src in sorted((ROOT / "profiles" / "codex").glob("*.toml")):
            plan.append((src, base / ".codex" / "agents" / src.name,
                         agent_text(src, args.profile)))
    for _, dest, _ in plan:
        if dest.exists() or dest.is_symlink():
            parser.error(f"already present, no changes made: {dest}")
    for src, dest, content in plan:
        print(dest)
        if args.dry_run:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if content is None:
            shutil.copytree(src, dest)
        else:
            with dest.open("x", encoding="utf-8") as stream:
                stream.write(content)


if __name__ == "__main__":
    main()
