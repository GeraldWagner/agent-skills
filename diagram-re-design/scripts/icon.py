#!/usr/bin/env python3
"""Print an offline icon as an inline <svg> snippet, so nobody has to read references/icons.md.

Usage:
    python3 scripts/icon.py --list
    python3 scripts/icon.py <name> <x> <y> [<color>] [<size>]

Defaults: color #6e6e73, size 18. The snippet carries aria-hidden="true", uses currentColor
(set through the color attribute) and is positioned by x/y inside the surrounding diagram SVG.
"""
import re
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "references" / "icons.md"
COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")


def load() -> dict[str, tuple[str, str]]:
    icons = {}
    for block in SOURCE.read_text(encoding="utf-8").split("\n### ")[1:]:
        name, _, rest = block.partition("\n")
        match = re.search(r"```svg\n(.*?)\n```", rest, re.S)
        if match:
            icons[name.strip()] = (rest.strip().split("\n", 1)[0], match.group(1))
    return icons


def render(svg: str, x: int, y: int, color: str, size: int) -> str:
    svg = svg.replace(' width="24" height="24"', f' x="{x}" y="{y}" width="{size}" height="{size}"', 1)
    return svg.replace("<svg ", f'<svg color="{color}" ', 1)


def main(argv: list[str]) -> int:
    icons = load()
    if argv[:1] == ["--list"]:
        for name, (description, _) in icons.items():
            print(f"{name}: {description}")
        return 0
    if len(argv) < 3:
        print(__doc__, file=sys.stderr)
        return 2
    name = argv[0]
    if name not in icons:
        print(f"unknown icon '{name}'. Run with --list.", file=sys.stderr)
        return 1
    try:
        x, y = int(argv[1]), int(argv[2])
        size = int(argv[4]) if len(argv) > 4 else 18
    except ValueError:
        print("x, y and size must be integers", file=sys.stderr)
        return 2
    color = argv[3] if len(argv) > 3 else "#6e6e73"
    if not COLOR.match(color):
        print("color must look like #0b6bcb", file=sys.stderr)
        return 2
    print(render(icons[name][1], x, y, color, size))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
