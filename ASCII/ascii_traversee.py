"""Courte animation pixel art d'un radeau avançant sur les vagues."""

import os
import sys
import time

PALETTE = [(14, 38, 68), (30, 104, 150), (116, 204, 220), (112, 72, 38), (184, 132, 72), (224, 224, 194)]
RESET = "\033[0m"


def ascii_traversee(cycles: int = 16, delai: float = 0.10) -> None:
    """Anime un radeau sur une mer ondulante sans effacer le récit."""
    if not sys.stdout.isatty() or os.environ.get("NO_COLOR"):
        print("       |\\")
        print("   ____|_\\____")
        print("  /___/___/___/   ~ ~ ~")
        print(" ~~~~~~~~~~~~~~~~~~~~~~~~~")
        return

    sys.stdout.write("\033[s")
    for phase in range(cycles):
        sys.stdout.write("\033[u")
        decalage = phase % 5
        lignes = [
            "                 5                 ",
            "                 5                 ",
            "              5555555              ",
            "           4444444444444           ",
            "           3333333333333           ",
            "  111  111 111  111  111 111  111  ",
            "  111111  111111  111111  111111   ",
            "  111  111 111  111  111 111  111  ",
        ]
        for y, row in enumerate(lignes):
            line = ""
            for x, char in enumerate(row):
                if char == " ":
                    line += " "
                    continue
                idx = int(char)
                if idx == 1 and (x + phase * 2 + y) % 7 < 2:
                    idx = 2
                r, g, b = PALETTE[idx]
                line += f"\033[38;2;{r};{g};{b}m█"
            sys.stdout.write(line + RESET + "\n")
        sys.stdout.flush()
        time.sleep(delai)
    sys.stdout.write("\033[u")
    sys.stdout.flush()
