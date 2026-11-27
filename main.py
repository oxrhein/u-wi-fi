#!/usr/bin/env python3
"""One Word for Your Wi-Fi — entry program.

The word is "Borrowed". It describes home Wi-Fi exactly as it is
lived: the network you are on is not really yours — it is borrowed,
the neighbour's signal reaching through the wall, the one you hop
onto when your own router gives up. The joke lands at once, with no
explaining needed: everyone has borrowed Wi-Fi, and everyone knows
the quiet guilt of it. It is true to how home Wi-Fi actually
behaves — flaky, shared, half yours — and it takes a surprising
angle instead of reaching for the words everyone else reaches for
(slow, laggy, buffering, dead). One word, spelled so a reader gets
it instantly.

The program writes exactly that one word to entry.txt in the output
folder and nothing else: no newline, no punctuation, no explanation.
The gate wants UTF-8 text of 1 to 20 characters that is not only
whitespace, and the checks below enforce that before anything is
written.
"""

import os
from pathlib import Path

# "Borrowed" — the Wi-Fi is not yours, it is borrowed: the neighbour's
# signal through the wall, the network you hop onto when your own
# router gives up. Funny at once, true to lived home Wi-Fi, and a
# fresh angle far from the slow/laggy/buffering cluster. Eight letters.
ENTRY_WORD = "Borrowed"


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_word(word: str) -> None:
    """One word only: alphabetic, no spaces, 1-20 characters."""
    assert word.isalpha(), "entry must be a single alphabetic word"
    assert " " not in word, "entry must not contain a space"
    # Exactly one token: splitting on any whitespace must leave one piece.
    assert len(word.split()) == 1, "entry must be exactly one token"
    assert 1 <= len(word) <= 20, "entry must be 1-20 characters"


def main() -> None:
    check_word(ENTRY_WORD)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_WORD, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the word.
    assert target.read_text(encoding="utf-8") == ENTRY_WORD
    assert 1 <= len(target.read_text(encoding="utf-8")) <= 20
    # Byte-exact: the file must hold the word and nothing else — no
    # trailing newline, no BOM, no padding, so the gate sees exactly
    # one word of 8 characters and the judge reads exactly that.
    assert target.stat().st_size == len(ENTRY_WORD.encode("utf-8"))


if __name__ == "__main__":
    main()
