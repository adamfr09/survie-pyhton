"""
ascii_kit_soin : kit de soin blanc avec une croix rouge au centre,
une poignée sur le dessus et un léger relief / ombre.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys

# Couleurs (R, V, B) :
# 0 = fond sombre, 1 = blanc cassé / ombre du kit, 2 = blanc pur (boîtier),
# 3 = gris clair / bordure / poignée, 4 = rouge foncé, 5 = rouge vif (croix)
PALETTE: list = [
    (22, 26, 34),
    (195, 202, 214),
    (246, 248, 252),
    (128, 136, 150),
    (155, 24, 34),
    (228, 42, 52),
]

LARGEUR: int = 48
HAUTEUR: int = 24  # 12 lignes dans le terminal avec '▀'

# Grille 48 x 24 : poignée en haut, mallette blanche, croix rouge bien centrée
KIT_SOIN: list = [
    "000000000000000000000000000000000000000000000000",
    "000000000000000000333333333333330000000000000000",
    "000000000000000000300000000000030000000000000000",
    "000000000000000000300000000000030000000000000000",
    "000000002222222222222222222222222222222222220000",
    "000000022222222222222222222222222222222222221000",
    "000000022222222222222255555522222222222222221000",
    "000000022222222222222255555522222222222222221000",
    "000000022222222222222255555522222222222222221000",
    "000000022222222222222255555522222222222222221000",
    "000000022222222225555555555555555552222222221000",
    "000000022222222225555555555555555552222222221000",
    "000000022222222225555555555555555552222222221000",
    "000000022222222225555555555555555552222222221000",
    "000000022222222222222255555522222222222222221000",
    "000000022222222222222255555522222222222222221000",
    "000000022222222222222255555522222222222222221000",
    "000000022222222222222255555522222222222222221000",
    "000000022222222222222222222222222222222222221000",
    "000000021111111111111111111111111111111111111000",
    "000000001111111111111111111111111111111111110000",
    "000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000",
]

VERSION_SIMPLE: str = """
                  +--------------+
                  |              |
    +-------------+--------------+-------------+
    |                  .----.                  |
    |                  |    |                  |
    |              .---'    '---.              |
    |              |            |              |
    |              '---.    .---'              |
    |                  |    |                  |
    |                  '----'                  |
    +------------------------------------------+
"""


def couleurs_disponibles() -> bool:
    """True si le terminal sait afficher les couleurs ANSI."""
    res: bool = False
    if not os.environ.get("NO_COLOR") and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")
        res = True
    return res


def fg(c: tuple) -> str:
    """Code ANSI pour la couleur du texte."""
    res: str = f"\033[38;2;{c[0]};{c[1]};{c[2]}m"
    return res


def bg(c: tuple) -> str:
    """Code ANSI pour la couleur du fond."""
    res: str = f"\033[48;2;{c[0]};{c[1]};{c[2]}m"
    return res


RESET: str = "\033[0m"


def rendre_kit_soin() -> list:
    """Convertit la grille du kit de soin en lignes ANSI avec '▀'."""
    lignes: list = []
    for y in range(0, HAUTEUR - 1, 2):
        haut: str = KIT_SOIN[y]
        bas: str = KIT_SOIN[y + 1]
        ligne: str = ""
        for x in range(LARGEUR):
            c_haut: tuple = PALETTE[int(haut[x])]
            c_bas: tuple = PALETTE[int(bas[x])]
            ligne += fg(c_haut) + bg(c_bas) + "▀"
        lignes.append(ligne + RESET)
    return lignes


def ascii_kit_soin() -> None:
    """Affiche le kit de soin blanc avec sa croix rouge."""
    if not couleurs_disponibles():
        print(VERSION_SIMPLE)
        return

    print()
    print("\n".join(rendre_kit_soin()))
    print()


if __name__ == "__main__":
    ascii_kit_soin()