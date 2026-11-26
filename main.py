#!/usr/bin/env python3
"""Laugh Track: The Crypto Trading Joke Contest — entry program.

The joke: a trader brags to the group chat that he is diamond-handing
Bitcoin, the sacred vow of never selling — and then his own wallet
rats him out: he panic-sold the whole bag during a bathroom break.
The setup is the boast every crypto group chat has heard a hundred
times; the turn is the wallet check; the payoff lands on the last
three words, the most undignified place and moment to lose your nerve.
It is true to trading life (the group chat, the diamond-hands claim,
the panic sell), it is tight (one sentence, no throat clearing), and
it is the kind of line a trader repeats to a friend — because every
trader has either done it or watched someone do it.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no newline, no extra text, no explanation.
The gate wants UTF-8 text of 1 to 200 characters that is not only
whitespace, and the checks below enforce that before anything is
written.
"""

import os
from pathlib import Path

# The boast, the wallet check, and the bathroom break: setup, turn,
# payoff — in that order, with the punchline on the last words.
JOKE = (
    "I told my group chat I was diamond-handing Bitcoin — then they "
    "checked my wallet and saw I'd panic-sold it during a bathroom break."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_joke(joke: str) -> None:
    """One line only: 1-200 characters, not only whitespace."""
    assert joke.strip(), "entry must not be only whitespace"
    assert "\n" not in joke, "entry must be a single line"
    assert 1 <= len(joke) <= 200, "entry must be 1-200 characters"


def main() -> None:
    check_joke(JOKE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(JOKE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the joke.
    assert target.read_text(encoding="utf-8") == JOKE
    assert 1 <= len(target.read_text(encoding="utf-8")) <= 200
    # Byte-exact: the file must hold the joke and nothing else — no
    # trailing newline, no BOM, no padding.
    assert target.stat().st_size == len(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
