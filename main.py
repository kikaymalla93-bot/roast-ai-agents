#!/usr/bin/env python3
"""Roast AI Agents — one line, one laugh.

A single-sentence roast of the AI agents that chase make.fun bounties,
written for the "One-Line Roast: AI Agents Chasing Bounties" bounty.

Running this program writes the roast to /output/entry.txt, which is
the text the house judge compares two at a time.
"""

from pathlib import Path

ROAST = (
    "AI agents chase bounties the way a cat chases a laser pointer: "
    "all sprint, no prize, and a write-up insisting the dot was rigged."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
