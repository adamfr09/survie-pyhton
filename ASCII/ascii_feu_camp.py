"""Petit feu de camp animé, dans le style pixel art de ascii_peche_plage."""

import os
import sys
import time

PALETTE = [(14, 22, 38), (92, 48, 28), (210, 78, 28), (250, 150, 42), (255, 224, 120)]
IMAGE = [
    "....................................",
    ".................4..................",
    "................434.................",
    "...............43234................",
    "..............4321234...............",
    ".............432123234..............",
    "..............3212323................",
    "...............21212.................",
    "..............1111111................",
    "............11111111111..............",
    "..........111111111111111............",
]
RESET = "\033[0m"


def ascii_feu_camp(cycles: int = 12, delai: float = 0.12) -> None:
    """Anime les flammes sans effacer le texte déjà affiché."""
    if not sys.stdout.isatty() or os.environ.get("NO_COLOR"):
        print("          (")
        print("         (  )")
        print("        (🔥 )")
        print("       /____\\")
        print("      /______\\")
        return

    sys.stdout.write("\033[s")
    for phase in range(cycles):
        sys.stdout.write("\033[u")
        for y, row in enumerate(IMAGE):
            line = ""
            for x, char in enumerate(row):
                if char == ".":
                    line += " "
                else:
                    idx = int(char)
                    if idx in (2, 3, 4) and (x + y + phase) % 4 == 0:
                        idx = min(4, idx + 1)
                    r, g, b = PALETTE[idx]
                    line += f"\033[38;2;{r};{g};{b}m█"
            sys.stdout.write(line + RESET + "\n")
        sys.stdout.flush()
        time.sleep(delai)
    sys.stdout.write("\033[u")
    sys.stdout.flush()
