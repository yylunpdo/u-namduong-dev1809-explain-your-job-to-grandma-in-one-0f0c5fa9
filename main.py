#!/usr/bin/env python3
"""Grandma, Your Knitting Videos Stay Polite Because I Read the
Internet's Rudest Notes: Explain Your Job to Grandma in One Line.

Pure-stdlib program: writes a single sentence (at most 25 words,
1-200 characters, the gate) to /output/entry.txt, or to a path
given as argv[1] for local tests.

The job is content moderation, explained through the one
consequence a grandma can picture at once: her knitting videos
stay clean because somebody reads the rude notes first. The
punchline is the soap -- the old punishment for swearing --
turned back on the grandchild who now keeps the internet polite.
"""
import os
import sys

LINE = (
    "Grandma, I'm a content moderator: I read the internet's "
    "rudest notes so your knitting videos never learn words "
    "you'd wash my mouth out for."
)


def main() -> int:
    text = LINE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 200, len(text.strip())
    assert len(text.strip().split()) <= 25, len(text.strip().split())
    assert "\n" not in text.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
