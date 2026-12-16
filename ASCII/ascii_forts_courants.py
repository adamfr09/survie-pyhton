"""
ascii_forts_courants : animation d'une mer agitée avec de forts courants,
traînées d'écume rapides et remous.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys
import time

# Palette :
# 0 = ciel sombre, 1 = eau profonde, 2 = courant moyen, 3 = courant rapide (bleu vif),
# 4 = écume / remous clair, 5 = crête d'écume blanche
PALETTE: list = [
    (16, 24, 44),
    (14, 54, 102),
    (24, 108, 166),
    (54, 168, 214),
    (155, 232, 248),
    (232, 250, 255),
]

LARGEUR: int = 72
HAUTEUR: int = 24  # 12 lignes dans le terminal avec '▀'

FRAMES_SIMPLE: list = [
    """
  >>>~~~>>>  ===>>>~~~  >>>===>>>  ~~~>>>===  >>>~~~>>>  ===>>>~~~  >>>
 ===>>>~~~>>>  ===>>>~~~  >>>===>>>  ~~~>>>===  >>>===>>>  ~~~>>>===
  ~~>>>===>>>~~~  ===>>>~~~>>>===  ~~~>>>===>>>  ===>>>~~~>>>===  ~~
  >>>===~~~>>>===  ~~~>>>===>>>===  >>>===~~~>>>  ~~~>>>===>>>===  >
  ===>>>~~~>>>===~~~  >>>===>>>===  ~~~>>>===>>>  ===>>>~~~>>>===
""",
    """
  >===>>>~~~  >>>===>>>  ~~~>>>===  >>>~~~>>>  ===>>>~~~  >>>===>>>
  >>>===~~~>>>===  ~~~>>>===>>>===  >>>===~~~>>>  ~~~>>>===>>>===  >
  ===>>>~~~>>>===~~~  >>>===>>>===  ~~~>>>===>>>  ===>>>~~~>>>===
  ~~>>>===>>>~~~  ===>>>~~~>>>===  ~~~>>>===>>>  ===>>>~~~>>>===  ~~
  >>>~~~>>>===  ~~~>>>===>>>  ~~~>>>===>>>  ~~~>>>===>>>  ~~~>>>===
""",
]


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


def construire_grille(phase: int) -> list:
    """Génère une grille avec de forts courants, traînées et remous rapides."""
    grille: list = []
    for y in range(HAUTEUR):
        ligne: list = []
        vitesse_ligne: int = 4 + (y % 4) * 2
        for x in range(LARGEUR):
            if y < 5:
                ligne.append(0)
            else:
                flux: int = (x * 2 + phase * vitesse_ligne + y * 7) % 24
                remous: int = ((x + phase * (vitesse_ligne + 1)) ^ (y * 3)) % 16

                if flux in (0, 1, 2) or remous == 0:
                    ligne.append(5)  # crête d'écume vive
                elif flux in (3, 4, 5, 6) or remous in (1, 2):
                    ligne.append(4)  # écume de courant / tourbillon
                elif flux < 13:
                    ligne.append(3)  # courant rapide
                elif flux < 19:
                    ligne.append(2)  # courant moyen
                else:
                    ligne.append(1)  # eau profonde
        grille.append(ligne)
    return grille


def rendre_grille(grille: list) -> list:
    """Convertit la grille de pixels en lignes ANSI avec '▀'."""
    lignes: list = []
    for y in range(0, len(grille) - 1, 2):
        haut: list = grille[y]
        bas: list = grille[y + 1]
        ligne: str = ""
        for x in range(LARGEUR):
            ligne += fg(PALETTE[haut[x]]) + bg(PALETTE[bas[x]]) + "▀"
        lignes.append(ligne + RESET)
    return lignes


def ascii_forts_courants(tours: int = 32, delai: float = 0.08) -> None:
    """Joue l'animation des forts courants."""
    if couleurs_disponibles():
        print()
        nb_lignes: int = HAUTEUR // 2
        for phase in range(tours):
            grille: list = construire_grille(phase)
            lignes: list = rendre_grille(grille)
            if phase > 0:
                print(f"\033[{nb_lignes}A", end="")
            print("\n".join(lignes))
            time.sleep(delai)
        print()
    else:
        for i in range(tours):
            frame: str = FRAMES_SIMPLE[i % len(FRAMES_SIMPLE)]
            if i > 0:
                print("\033[6A", end="")
            print(frame)
            time.sleep(0.12)


if __name__ == "__main__":
    ascii_forts_courants()