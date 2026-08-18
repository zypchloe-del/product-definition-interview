#!/usr/bin/env python3
"""Dependency-free checks for the public repository."""

from __future__ import annotations

import re
import struct
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "skills" / "product-definition-interview"

REQUIRED_FILES = (
    ROOT / "LICENSE",
    ROOT / "README.md",
    ROOT / "README.zh-CN.md",
    ROOT / "assets" / "social-preview.png",
    SKILL_ROOT / "SKILL.md",
    SKILL_ROOT / "agents" / "openai.yaml",
    SKILL_ROOT / "references" / "interview-regression-cases.md",
    SKILL_ROOT / "references" / "product-definition-coverage-schema.md",
    ROOT / "examples" / "messy-idea.md",
    ROOT / "examples" / "correction-and-supersession.md",
    ROOT / "examples" / "resume-an-interview.md",
)

CORE_ANCHORS = (
    "Fact-Type Discipline",
    "Current-Truth Status Discipline",
    "Question Admission Gate",
    "Owner-Burden Gate",
    "Journey Closure Walkthrough",
    "Core Experience Closure",
    "Forbidden Substitute",
    "Full Interview",
    "Gap Audit",
    "Resume Interview",
    "Unsupported-Inference Scan",
)

PRIVATE_MARKERS = ("/Users/", "file://")


def main() -> int:
    errors: list[str] = []

    for path in REQUIRED_FILES:
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(ROOT)}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    skill_text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill_text.startswith("---\nname: product-definition-interview\n"):
        errors.append("incorrect skill frontmatter name")

    for anchor in CORE_ANCHORS:
        if anchor not in skill_text:
            errors.append(f"missing core anchor: {anchor}")

    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    if not license_text.startswith("MIT License\n"):
        errors.append("LICENSE is not MIT")

    social_preview = ROOT / "assets" / "social-preview.png"
    with social_preview.open("rb") as image_file:
        header = image_file.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append("social preview is not a PNG")
    elif len(header) < 24:
        errors.append("social preview PNG header is incomplete")
    else:
        width, height = struct.unpack(">II", header[16:24])
        if (width, height) != (1280, 640):
            errors.append(
                f"social preview must be 1280x640, got {width}x{height}"
            )
        if social_preview.stat().st_size >= 1_000_000:
            errors.append("social preview must be under 1 MB")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if path == Path(__file__).resolve():
            continue
        for marker in PRIVATE_MARKERS:
            if marker.casefold() in text.casefold():
                errors.append(f"private path marker in {path.relative_to(ROOT)}")
        if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
            errors.append(f"email address in {path.relative_to(ROOT)}")
        if re.search(r"(?<!\d)(?:\d{1,3}\.){3}\d{1,3}(?!\d)", text):
            errors.append(f"IPv4 address in {path.relative_to(ROOT)}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    file_count = sum(
        1
        for path in ROOT.rglob("*")
        if path.is_file() and ".git" not in path.parts
    )
    print(f"Package checks passed: {file_count} files inspected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
