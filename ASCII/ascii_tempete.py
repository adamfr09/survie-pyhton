"""Scène animée de tempête avec pluie, vagues et éclairs."""

import os
import sys
import time

PALETTE = [
    (10, 14, 28), (36, 42, 62), (18, 56, 88), (145, 220, 240),
    (120, 165, 215), (245, 250, 175), (48, 38, 34),
]

FOND = [
    "000000111111110000000011111111110000000011111111000000111111111100000000",
    "000111111111111100001111111111111100001111111111110011111111111111000000",
    "001111111111111111111111111111111111111111111111111111111111111111110000",
    "011111111111111111111111111111111111111111111111111111111111111111111100",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "011111111111111111111111111111111111111111111111111111111111111111111100",
    "000111111111111111111111111111111111111111111111111111111111111111110000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "222222222222222222222222222222222222222222222222222222222222222222222222",
    "666666666666666666666666666666666666666666666666666666666666666666666666",
    "666666666666666666666666666666666666666666666666666666666666666666666666",
]

VERSION_SIMPLE = """
              . . . . . . . . . . . . . . . . . .
       . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . .
          / / / / / / / / / / / / / / / / /
       / / / / / / / / / / / / / / / / / / /
             *                 *
            /                 /
       ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
    ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
   ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
  ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
   ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
    ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
"""
RESET = "\033[0m"


def couleurs_disponibles() -> bool:
    """Vérifie si la sortie est un terminal compatible avec les couleurs ANSI."""
    disponible = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
    if disponible and os.name == "nt":
        os.system("")
    return bool(disponible)


def construire_grille(phase: int) -> list:
    """Construit une image de tempête différente selon la phase d'animation."""
    grille = []
    eclair = phase % 16 in (5, 6, 7, 13)
    for y, ligne_fond in enumerate(FOND):
        ligne = []
        for x, caractere in enumerate(ligne_fond):
            pixel = int(caractere)
            if 16 <= y <= 33:
                vague = 18 + (1 if (x + phase * 2) % 8 < 4 else -1)
                if y == vague or (y > 19 and (y + phase * 2) % 6 == 0 and (x + phase * 4) % 10 < 4):
                    pixel = 3
            if y < 34 and (x + y * 2 + phase * 5) % 11 == 0 and (y + phase * 3) % 7 in (0, 1):
                pixel = 4
            if eclair and y < 19 and (x == 44 + (y - 7) // 2 or (y in (11, 14) and x == 45 + (y - 7) // 2)) and y >= 7:
                pixel = 5
            elif eclair and y < 8 and pixel == 0 and (x + y * 5 + phase) % 19 == 0:
                pixel = 5
            ligne.append(pixel)
        grille.append(ligne)
    return grille


def rendre_image(grille: list) -> list:
    """Convertit la grille en demi-blocs colorés pour le terminal."""
    lignes = []
    for y in range(0, len(grille), 2):
        ligne = ""
        for x in range(len(grille[0])):
            haut, bas = PALETTE[grille[y][x]], PALETTE[grille[y + 1][x]]
            ligne += f"\033[38;2;{haut[0]};{haut[1]};{haut[2]}m\033[48;2;{bas[0]};{bas[1]};{bas[2]}m▀"
        lignes.append(ligne + RESET)
    return lignes


def rendre_ascii(grille: list) -> list:
    """Convertit la grille en caractères lisibles quand les couleurs ne sont pas disponibles."""
    symboles = (" ", "#", "~", "=", "/", "*", "@")
    lignes = []
    for y in range(0, len(grille), 2):
        ligne = ""
        for x in range(len(grille[0])):
            haut = symboles[grille[y][x]]
            bas = symboles[grille[y + 1][x]]
            # Deux niveaux de dessin sont regroupés en un caractère visible.
            if haut == bas:
                ligne += haut
            elif haut == " ":
                ligne += bas
            else:
                ligne += haut
        lignes.append(ligne.rstrip())
    return lignes


def ascii_tempete(cycles: int = 36, delai: float = 0.08) -> None:
    """Anime la tempête en réécrivant uniquement sa zone, sans effacer l'historique."""
    if not couleurs_disponibles():
        # Certains panneaux de sortie (IDE, consoles intégrées) ne gèrent pas ANSI.
        # On affiche alors la même scène avec des symboles, jamais les chiffres de la grille.
        print("\\n".join(rendre_ascii(construire_grille(5))))
        print()
        return

    hauteur = len(FOND) // 2
    # Sauvegarde la position juste après le récit précédent. Chaque image est
    # redessinée à cet endroit : les lignes affichées avant l'animation restent intactes.
    sys.stdout.write("\033[s")
    for phase in range(cycles):
        sys.stdout.write("\033[u")
        sys.stdout.write("\n".join(rendre_image(construire_grille(phase))) + "\n")
        sys.stdout.flush()
        time.sleep(delai)
    # Laisse la dernière image visible et place le curseur juste en dessous.
    sys.stdout.write("\033[u")
    sys.stdout.write("\n".join(rendre_image(construire_grille(cycles - 1))) + "\n")
    sys.stdout.flush()
