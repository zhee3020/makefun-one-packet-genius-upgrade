#!/usr/bin/env python3
"""Entry for make.fun 'One Packet, One Genius Upgrade'.

Writes one instant-noodle upgrade sentence to entry.txt
(gate: UTF-8, 1-180 chars).
"""
import os

ENTRY = (
    "Crack an egg into the boiling noodles, kill the heat, and let the "
    "residual steam poach it into silk while chili oil blooms on top."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 180 characters."""
    assert text.strip() and len(text) <= 180, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
