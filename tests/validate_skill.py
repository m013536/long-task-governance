from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "long-task-governance"
SKILL_PATH = SKILL_DIR / "SKILL.md"


def require(condition: bool, message: str, failures: list[str]) -> None:
    if not condition:
        failures.append(message)


def main() -> int:
    failures: list[str] = []
    skill = SKILL_PATH.read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    frontmatter = re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL)
    require(frontmatter is not None, "SKILL.md must start with YAML frontmatter", failures)

    metadata = frontmatter.group(1) if frontmatter else ""
    name_match = re.search(r"^name:\s*(.+)$", metadata, re.MULTILINE)
    description_match = re.search(r"^description:\s*(.+)$", metadata, re.MULTILINE)
    name = name_match.group(1).strip().strip("\"'") if name_match else ""
    description = (
        description_match.group(1).strip().strip("\"'")
        if description_match
        else ""
    )

    require(name == SKILL_DIR.name, "skill name must match its directory", failures)
    require(description.startswith("Use when "), "description must start with 'Use when '", failures)
    require(len(description) <= 500, "description must be at most 500 characters", failures)
    require(
        any(term in description.lower() for term in ("multiple sessions", "multi-session")),
        "description must identify multi-session work",
        failures,
    )
    require(
        "one focused session" in description.lower(),
        "description must exclude work likely to finish in one focused session",
        failures,
    )

    body_checks = {
        "governance levels": all(
            heading in skill for heading in ("### Lite", "### Standard", "### Strict")
        ),
        "repository reconciliation": "Repository Reconciliation" in skill,
        "repository reality precedence": "Repository reality" in skill,
        "persistent verification evidence": "Last Verification" in skill,
        "requirement decision states": all(
            state in skill for state in ("pending", "accepted", "rejected")
        ),
        "existing layout compatibility": "Do not migrate" in skill,
        "template reference": "references/templates.md" in skill,
        "evaluation reference": "references/evaluations.md" in skill,
    }
    for label, present in body_checks.items():
        require(present, f"SKILL.md is missing {label}", failures)

    required_files = [
        SKILL_DIR / "references" / "templates.md",
        SKILL_DIR / "references" / "evaluations.md",
        SKILL_DIR / "agents" / "openai.yaml",
    ]
    for path in required_files:
        require(path.is_file(), f"missing required file: {path.relative_to(ROOT)}", failures)

    metadata_path = SKILL_DIR / "agents" / "openai.yaml"
    if metadata_path.is_file():
        openai_yaml = metadata_path.read_text(encoding="utf-8")
        require(
            "$long-task-governance" in openai_yaml,
            "openai.yaml default prompt must mention $long-task-governance",
            failures,
        )
        require(
            "allow_implicit_invocation: true" in openai_yaml,
            "openai.yaml must explicitly allow implicit invocation",
            failures,
        )

    require(
        "$HOME/.agents/skills" in readme,
        "README must document the Codex user skill location",
        failures,
    )
    require(
        "$REPO_ROOT/.agents/skills" in readme,
        "README must document the Codex repository skill location",
        failures,
    )

    if failures:
        print("Skill validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Skill validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
