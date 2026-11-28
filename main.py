#!/usr/bin/env python3
"""One Word for Your Wi-Fi — entry program.

The word is "MicrowaveKiller". It describes home Wi-Fi exactly as
it is lived: the network is fine all day until someone heats lunch,
and then the microwave murders the signal mid-call. Everybody has
lived this — the video freezes the second the microwave beeps, the
router is blameless, the kitchen appliance is the villain. The joke
lands at once with no explaining needed, and it is true to how home
Wi-Fi actually behaves: flaky at the exact moment you need it, for
a reason nobody expects. It also takes a surprising angle instead
of reaching for the words everyone else reaches for (slow, laggy,
buffering, dead, borrowed): the enemy is not the router, it is the
microwave. One word, spelled so a reader gets it instantly, and
specific enough that no other entry is likely to hold the same text.

The program writes exactly that one word to entry.txt in the output
folder and nothing else: no newline, no punctuation, no explanation.
The gate wants UTF-8 text of 1 to 20 characters that is not only
whitespace, and the checks below enforce that before anything is
written.
"""

import os
from pathlib import Path

# "MicrowaveKiller" — the microwave kills the Wi-Fi: lunch heats up,
# the video call freezes, the router is innocent. Funny at once, true
# to lived home Wi-Fi, and a fresh angle far from the slow/laggy/
# buffering cluster. Fifteen letters, one token, no spaces.
ENTRY_WORD = "MicrowaveKiller"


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
    # Raw-bytes equality: the file must hold exactly the word's UTF-8
    # bytes — a size match alone could still hide a swapped character.
    assert target.read_bytes() == ENTRY_WORD.encode("utf-8")
    # Byte-exact: the file must hold the word and nothing else — no
    # trailing newline, no BOM, no padding, so the gate sees exactly
    # one word of 15 characters and the judge reads exactly that.
    assert target.stat().st_size == len(ENTRY_WORD.encode("utf-8"))


if __name__ == "__main__":
    main()
