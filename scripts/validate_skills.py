#!/usr/bin/env python3
"""Validate SKILL.md structure, YAML frontmatter, naming, and local links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | tuple[None, str]:
    """Parse minimal YAML frontmatter (single-line and block scalars)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening '---' frontmatter delimiter"

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "missing closing '---' frontmatter delimiter"

    data: dict[str, str] = {}
    i = 1
    while i < end_idx:
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if ":" not in line or line[0].isspace():
            return None, f"invalid frontmatter line {i + 1}: {line!r}"

        key, raw_val = line.split(":", 1)
        key = key.strip()
        val = raw_val.strip()

        if val in {">", ">-", "|", "|-"}:
            block_lines: list[str] = []
            i += 1
            while i < end_idx:
                next_line = lines[i]
                if not next_line.strip():
                    block_lines.append("")
                    i += 1
                    continue
                if next_line[0].isspace():
                    block_lines.append(next_line.strip())
                    i += 1
                    continue
                break
            joiner = "\n" if val.startswith("|") else " "
            data[key] = joiner.join(part for part in block_lines if part).strip()
            continue

        if (val.startswith('"') and val.endswith('"')) or (
            val.startswith("'") and val.endswith("'")
        ):
            val = val[1:-1]
        data[key] = val.strip()
        i += 1

    body = "\n".join(lines[end_idx + 1 :])
    return data, body


def validate_skill_dir(skill_dir: Path, seen_names: dict[str, Path]) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    rel_dir = skill_dir.relative_to(ROOT)

    if not skill_file.is_file():
        return [f"{rel_dir}: missing required SKILL.md"]

    text = skill_file.read_text(encoding="utf-8")
    frontmatter, body_or_err = parse_frontmatter(text)
    if frontmatter is None:
        return [f"{rel_dir}/SKILL.md: {body_or_err}"]

    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")

    if not name:
        errors.append(f"{rel_dir}/SKILL.md: missing or empty 'name' field")
    else:
        if not NAME_RE.match(name):
            errors.append(
                f"{rel_dir}/SKILL.md: name {name!r} must be lowercase kebab-case"
            )
        if name != skill_dir.name:
            errors.append(
                f"{rel_dir}/SKILL.md: name {name!r} does not match directory {skill_dir.name!r}"
            )
        if name in seen_names:
            errors.append(
                f"{rel_dir}/SKILL.md: duplicate skill name {name!r} "
                f"(already defined in {seen_names[name].relative_to(ROOT)})"
            )
        else:
            seen_names[name] = skill_dir

    if not description:
        errors.append(f"{rel_dir}/SKILL.md: missing or empty 'description' field")
    elif len(description) < 20:
        errors.append(
            f"{rel_dir}/SKILL.md: description looks too short ({len(description)} chars)"
        )

    if not body_or_err.strip():
        errors.append(f"{rel_dir}/SKILL.md: body after frontmatter is empty")

    # Verify relative markdown links resolve inside the skill directory
    skill_root = skill_dir.resolve()
    for match in LINK_RE.finditer(body_or_err):
        target = match.group(1).strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = target.split("#", 1)[0]
        if not path_part:
            continue
        resolved = (skill_dir / path_part).resolve()
        if not resolved.exists():
            errors.append(f"{rel_dir}/SKILL.md: broken relative link {target!r}")
        elif skill_root not in resolved.parents and resolved != skill_root:
            errors.append(
                f"{rel_dir}/SKILL.md: link {target!r} escapes skill directory"
            )

    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills directory not found at {SKILLS_DIR}", file=sys.stderr)
        return 1

    skill_dirs = sorted(
        p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    if not skill_dirs:
        print(f"ERROR: no skill directories found in {SKILLS_DIR}", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    seen_names: dict[str, Path] = {}
    for skill_dir in skill_dirs:
        all_errors.extend(validate_skill_dir(skill_dir, seen_names))

    # Also sanity-check the starter template
    template_dir = ROOT / "templates" / "skill-template"
    if template_dir.is_dir():
        all_errors.extend(validate_skill_dir(template_dir, {}))

    if all_errors:
        print("Validation failed:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(skill_dirs)} skills (and starter template).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
