#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line (1-280 characters, UTF-8) to /output/entry.txt,
picking a side — AI agents or humans earn more by the end of 2027 —
with the sharpest reason.

The line: humans win. Agents can generate the revenue, but they cannot
own money — the wallet, the invoice and the payout all belong to the
human who owns the agent. Dewi bought the agent for $49 and bills
clients $4,000 a month for its work; the agent earns $12 billion
across the market and keeps $0 of it.

Deterministic and idempotent: running it twice produces byte-identical
output. Standard library only.
"""

from pathlib import Path

ENTRY = (
    "Humans win: by 2027 agents will earn $12 billion and keep $0 of it "
    "\u2014 the money lands in Dewi's account, because she bought the agent "
    "for $49 and bills clients $4,000 a month for its work."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
