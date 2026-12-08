"""Illustration pixel art d'un coffre découvert sur la plage."""

import os
import sys
import time

PALETTE = [(18, 30, 48), (88, 48, 24), (150, 88, 42), (220, 178, 92), (238, 218, 150)]
GRILLE = [
    "....................................",
    ".............333333333..............",
    "............3222222223..............",
    "...........322222222223.............",
    "..........22222222222222............",
    "..........21111111111112............",
    "..........21131111131112............",
    "..........21111141111112............",
    "..........21111141111112............",
    "..........22222222222222............",
    "...........333333333333.............",
    "............3333333333..............",
]
RESET = "\033[0m"


def ascii_coffre(cycles: int = 8, delai: float = 0.10) -> None:
    """Fait scintiller la serrure pour mettre le coffre en valeur."""
    if not sys.stdout.isatty() or os.environ.get("NO_COLOR"):
        print("          __________")
        print("         /_________/|")
        print("        |  [  * ]  |")
        print("        |__________|")
        return

    sys.stdout.write("\033[s")
    for phase in range(cycles):
        sys.stdout.write("\033[u")
        for y, row in enumerate(GRILLE):
            line = ""
            for x, char in enumerate(row):
                if char == ".":
                    line += " "
                else:
                    idx = int(char)
                    if idx == 4 and phase % 2:
                        idx = 3
                    r, g, b = PALETTE[idx]
                    line += f"\033[38;2;{r};{g};{b}m█"
            sys.stdout.write(line + RESET + "\n")
        sys.stdout.flush()
        time.sleep(delai)
    sys.stdout.write("\033[u")
    sys.stdout.flush()
