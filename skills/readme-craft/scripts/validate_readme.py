#!/usr/bin/env python3
"""Validate public README structure, links, privacy, and Mermaid hygiene."""

from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import unquote


SKIP_DIRS = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "vendor",
    "build",
    "dist",
    ".playwright-cli",
}

LANGUAGE_LABELS = (
    "English",
    "简体中文",
    "繁體中文",
    "Español",
    "Deutsch",
    "日本語",
    "Русский",
    "Português",
    "한국어",
)

PRIVATE_PATTERNS = {
    "Windows user path": re.compile(r"(?i)[A-Z]:[\\/]Users[\\/][^\\/\s<]+"),
    "macOS user path": re.compile(r"/Users/[^/\s<]+"),
    "Linux home path": re.compile(r"/home/[^/\s<]+"),
    "AppData path": re.compile(r"(?i)AppData[\\/]Local[\\/](?:Temp|Packages)"),
    "credential assignment": re.compile(
        r"(?i)\b(?:api[_-]?key|access[_-]?token|secret|password|passwd|pwd|client[_-]?secret)\b"
        r"\s*[=:]\s*[\"']?[A-Za-z0-9_./+=:@\-]{8,}"
    ),
    "Bearer token": re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=\-]{16,}"),
    "GitHub token": re.compile(
        r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"
    ),
    "AWS access key": re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    "private key header": re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----"),
}

META_PATTERNS = (
    re.compile(r"(?i)aligned with .*readme"),
    re.compile(r"(?i)inspired by .*readme"),
    re.compile(r"参考.{0,30}README.{0,20}风格"),
    re.compile(r"对齐.{0,30}README"),
)

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
MERMAID_RE = re.compile(r"```mermaid\s*\n(.*?)\n```", re.DOTALL | re.IGNORECASE)
TABLE_DIVIDER_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*$")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, path: Path, message: str) -> None:
        self.errors.append(f"{path}: {message}")

    def warn(self, path: Path, message: str) -> None:
        self.warnings.append(f"{path}: {message}")


def is_readme(path: Path) -> bool:
    return bool(re.fullmatch(r"README(?:[._-].+)?\.md", path.name, re.IGNORECASE))


def discover_readmes(root: Path) -> list[Path]:
    result: list[Path] = []
    for path in root.rglob("README*.md"):
        if not path.is_file() or not is_readme(path):
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        result.append(path)
    return sorted(result, key=lambda item: (len(item.relative_to(root).parts), str(item)))


def strip_markdown(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*_~]", "", text)
    return text.strip()


def strip_fenced_blocks(text: str) -> str:
    """Remove fenced code while retaining line boundaries."""
    output: list[str] = []
    fence_char = ""
    fence_length = 0
    for line in text.splitlines(keepends=True):
        if not fence_char:
            match = re.match(r"^[ \t]{0,3}(`{3,}|~{3,})", line)
            if match:
                marker = match.group(1)
                fence_char = marker[0]
                fence_length = len(marker)
                output.append("\n" if line.endswith("\n") else "")
            else:
                output.append(line)
            continue

        if re.match(
            rf"^[ \t]{{0,3}}{re.escape(fence_char)}{{{fence_length},}}[ \t]*(?:\r?\n)?$",
            line,
        ):
            fence_char = ""
            fence_length = 0
        output.append("\n" if line.endswith("\n") else "")
    return "".join(output)


def markdown_destinations(text: str) -> list[str]:
    """Extract inline link and image destinations with balanced parentheses."""
    text = strip_fenced_blocks(text)
    destinations: list[str] = []
    cursor = 0
    while True:
        marker = text.find("](", cursor)
        if marker == -1:
            break
        index = marker + 2
        if index < len(text) and text[index] == "<":
            end = text.find(">", index + 1)
            if end != -1:
                destinations.append(text[index : end + 1])
                cursor = end + 1
                continue

        start = index
        depth = 0
        escaped = False
        while index < len(text):
            char = text[index]
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == "(":
                depth += 1
            elif char == ")":
                if depth == 0:
                    destinations.append(text[start:index])
                    index += 1
                    break
                depth -= 1
            index += 1
        cursor = max(index, marker + 2)
    return destinations


def github_slug(text: str) -> str:
    text = strip_markdown(text).lower()
    kept: list[str] = []
    for char in text:
        category = unicodedata.category(char)
        if char in {" ", "-", "_"} or category[0] in {"L", "N", "M"}:
            kept.append(char)
    return re.sub(r"[ _]+", "-", "".join(kept))


def anchors_for(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    path = path.resolve()
    if path in cache:
        return cache[path]
    text = strip_fenced_blocks(path.read_text(encoding="utf-8"))
    anchors = set(re.findall(r"<a\s+(?:name|id)=[\"']([^\"']+)[\"']", text, re.I))
    counts: Counter[str] = Counter()
    for _, heading in HEADING_RE.findall(text):
        base = github_slug(heading)
        if not base:
            continue
        index = counts[base]
        anchors.add(base if index == 0 else f"{base}-{index}")
        counts[base] += 1
    cache[path] = anchors
    return anchors


def split_link(raw: str) -> tuple[str, str]:
    target = raw.strip()
    angle_wrapped = target.startswith("<") and target.endswith(">")
    if angle_wrapped:
        target = target[1:-1]
    if not angle_wrapped and " " in target and not target.startswith("#"):
        target = target.split(" ", 1)[0]
    path_part, _, fragment = target.partition("#")
    path_part = path_part.split("?", 1)[0]
    return unquote(path_part), unquote(fragment)


def has_exact_path_case(base: Path, raw_path: str) -> bool:
    """Check relative path casing even on case-insensitive filesystems."""
    if not raw_path or Path(raw_path).is_absolute():
        return True
    current = base
    for part in re.split(r"[\\/]", raw_path):
        if part in {"", "."}:
            continue
        if part == "..":
            current = current.parent
            continue
        try:
            names = {child.name for child in current.iterdir()}
        except OSError:
            return True
        if part not in names:
            return not any(name.casefold() == part.casefold() for name in names)
        current /= part
    return True


def check_links(path: Path, text: str, report: Report, anchor_cache: dict[Path, set[str]]) -> None:
    for raw in markdown_destinations(text):
        path_part, fragment = split_link(raw)
        if re.match(r"(?i)^(?:https?|mailto|tel|data|javascript):", path_part) or path_part.startswith("//"):
            continue
        destination = path if not path_part else (path.parent / path_part).resolve()
        if destination.is_dir():
            readme_candidate = destination / "README.md"
            if fragment and readme_candidate.exists():
                destination = readme_candidate
            else:
                continue
        if path_part and not destination.exists():
            report.error(path, f"missing local link target: {raw}")
            continue
        if path_part and not has_exact_path_case(path.parent, path_part):
            report.error(path, f"local link target has incorrect letter case: {raw}")
            continue
        if fragment and destination.exists() and destination.suffix.lower() == ".md":
            try:
                anchors = anchors_for(destination, anchor_cache)
            except UnicodeDecodeError:
                report.error(path, f"linked Markdown file is not valid UTF-8: {raw}")
                continue
            if fragment not in anchors:
                report.error(path, f"missing Markdown anchor: {raw}")


def check_tables(path: Path, text: str, report: Report) -> None:
    for line_number, line in enumerate(text.splitlines(), 1):
        if not TABLE_DIVIDER_RE.match(line):
            continue
        columns = len([cell for cell in line.strip().strip("|").split("|") if cell.strip()])
        if columns > 4:
            report.warn(path, f"line {line_number}: table has {columns} columns")


def check_mermaid(path: Path, text: str, report: Report) -> None:
    for index, block in enumerate(MERMAID_RE.findall(text), 1):
        style_lines = [
            line.strip()
            for line in block.splitlines()
            if line.strip().startswith(("style ", "classDef "))
        ]
        if "flowchart" in block and not style_lines:
            report.warn(path, f"Mermaid block {index}: flowchart has no explicit color styles")
        for line in style_lines:
            if "color:#000" not in line.replace(" ", ""):
                report.error(path, f"Mermaid block {index}: style lacks color:#000: {line}")

        incoming: Counter[str] = Counter()
        for line in block.splitlines():
            match = re.search(r"(?:-->|-\.->|\.->)\s*([A-Za-z][A-Za-z0-9_]*)\s*(?:[\[(]|$)", line)
            if match:
                incoming[match.group(1)] += 1
        if incoming and max(incoming.values()) > 4:
            node, count = incoming.most_common(1)[0]
            report.warn(
                path,
                f"Mermaid block {index}: node {node} has {count} incoming branches; render for excessive height",
            )


def language_labels(text: str) -> set[str]:
    return {label for label in LANGUAGE_LABELS if f"**{label}**" in text}


def language_for_path(path: Path, root: Path) -> str | None:
    relative = path.relative_to(root)
    if path.name.casefold() == "readme.md" and "lang" not in {part.casefold() for part in relative.parts}:
        return "English"
    key = path.stem.upper().replace("-", "_").replace(".", "_")
    if any(token in key for token in ("ZH_TW", "ZH_HK", "ZH_HANT", "TW", "HANT")):
        return "繁體中文"
    if any(token in key for token in ("ZH_CN", "ZH_HANS", "ZH", "CN", "HANS")):
        return "简体中文"
    for token, label in (
        ("ES", "Español"),
        ("DE", "Deutsch"),
        ("JA", "日本語"),
        ("JP", "日本語"),
        ("RU", "Русский"),
        ("PT", "Português"),
        ("KO", "한국어"),
        ("KR", "한국어"),
    ):
        if re.search(rf"(?:^|_){token}(?:_|$)", key):
            return label
    return None


def check_language_navigation(
    root: Path,
    full_pages: list[tuple[Path, str]],
    report: Report,
) -> None:
    def group_for(relative: Path) -> Path:
        parts = relative.parts
        lowered = [part.casefold() for part in parts]
        for index in range(len(parts) - 1):
            if lowered[index : index + 2] == ["docs", "lang"]:
                return Path(*parts[:index]) if index else Path(".")
        return relative.parent

    groups: dict[Path, list[tuple[Path, str]]] = {}
    for relative, text in full_pages:
        groups.setdefault(group_for(relative), []).append((relative, text))

    for pages in groups.values():
        expected_paths = {
            label: relative
            for relative, _ in pages
            if (label := language_for_path(root / relative, root)) is not None
        }
        if len(expected_paths) < 2:
            continue
        expected = set(expected_paths)
        expected_order = [label for label in LANGUAGE_LABELS if label in expected]

        for relative, text in pages:
            current = language_labels(text)
            if current != expected:
                missing = ", ".join(label for label in expected_order if label not in current) or "none"
                extra = ", ".join(label for label in LANGUAGE_LABELS if label in current - expected) or "none"
                report.error(
                    relative,
                    f"language navigation differs from discovered language files; missing={missing}; extra={extra}",
                )
                continue

            positions = [text.find(f"**{label}**") for label in expected_order]
            if positions != sorted(positions):
                report.error(relative, "language navigation order is inconsistent")

            for label in expected_order:
                match = re.search(
                    rf"\[\*\*{re.escape(label)}\*\*\]\(([^)\n]+)\)",
                    text,
                )
                if not match:
                    report.error(relative, f"language navigation lacks a link for {label}")
                    continue
                path_part, _ = split_link(match.group(1))
                source = (root / relative).parent
                destination = root / expected_paths[label]
                actual = source if not path_part else source / path_part
                if actual.resolve() != destination.resolve():
                    report.error(relative, f"language link for {label} points elsewhere")
                elif path_part and not has_exact_path_case(source, path_part):
                    report.error(relative, f"language link for {label} has incorrect letter case")


def check_full_page(path: Path, text: str, report: Report) -> None:
    if '<div align="center">' not in text:
        report.error(path, "full README lacks a centered hero")
    if not re.search(r"^#\s+\S", text, re.MULTILINE):
        report.error(path, "full README lacks an H1 title")

    badge_count = len(re.findall(r"img\.shields\.io", text, re.I))
    if badge_count < 8:
        report.warn(path, f"only {badge_count} shields.io badges; target two balanced rows of 8–9")
    if badge_count and not re.search(r"(?i)(?:EF4444|DC2626|E11D48|critical|important|red)", text):
        report.warn(path, "badge set has no meaningful red badge")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    parser.add_argument(
        "--deny-token",
        action="append",
        default=[],
        help="case-insensitive private token or old name that must not appear",
    )
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    report = Report()
    if not root.is_dir():
        print(f"ERROR: repository root does not exist: {root}", file=sys.stderr)
        return 2

    readmes = discover_readmes(root)
    if not readmes:
        print(f"ERROR: no README files found under {root}", file=sys.stderr)
        return 2

    anchor_cache: dict[Path, set[str]] = {}
    full_pages: list[tuple[Path, str]] = []
    for path in readmes:
        relative = path.relative_to(root)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            report.error(relative, "README is not valid UTF-8")
            continue

        if "{{" in text or "}}" in text:
            report.error(relative, "unresolved template placeholder")

        for label, pattern in PRIVATE_PATTERNS.items():
            if pattern.search(text):
                report.error(relative, f"possible private content: {label}")
        for token in args.deny_token:
            if token.casefold() in text.casefold():
                report.error(relative, f"denied token found: {token}")
        for pattern in META_PATTERNS:
            if pattern.search(text):
                report.warn(relative, "README contains presentation-process meta commentary")
        if re.search(r"^#{1,6}\s+(?:🆕|⚠️?)", text, re.MULTILINE):
            report.warn(relative, "heading uses an icon with inconsistent GitHub rendering")

        check_links(path, text, report, anchor_cache)
        check_tables(relative, text, report)
        check_mermaid(relative, text, report)

        is_full = (
            relative == Path("README.md")
            or "docs/lang" in relative.as_posix()
            or (relative.parent == Path(".") and language_for_path(path, root) is not None)
        )
        if is_full:
            check_full_page(relative, text, report)
            full_pages.append((relative, text))

    check_language_navigation(root, full_pages, report)

    for message in report.warnings:
        print(f"WARN: {message}")
    for message in report.errors:
        print(f"ERROR: {message}")

    print(
        f"Checked {len(readmes)} README file(s): "
        f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)"
    )
    return 1 if report.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
