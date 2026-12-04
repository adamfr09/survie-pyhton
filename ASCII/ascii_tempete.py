"""
ascii_tempete : scène animée de tempête en mer et sur le littoral,
avec pluie oblique, vagues agitées et éclairs.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys
import time

# Couleurs (R, V, B) :
# 0 = ciel d'orage sombre, 1 = nuages lourds, 2 = mer agitée,
# 3 = écume / vagues hautes, 4 = pluie oblique, 5 = éclair / lueur orageuse,
# 6 = rocher / rivage sombre
PALETTE = [
    (10, 14, 28),
    (36, 42, 62),
    (18, 56, 88),
    (145, 220, 240),
    (120, 165, 215),
    (245, 250, 175),
    (48, 38, 34),
]

# Fond de base (72 colonnes x 36 lignes -> 18 lignes dans le terminal)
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
  (@@@)   (@@@@@)   (@@@)     ⚡   (@@@@@)   (@@@)
   / / / / / / / / / / / / / / / / / / / / / / / / / /
  / / / / / / / / / / / / / / / / / / / / / / / / / / /
  ~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~
 ~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^~^
"""


def couleurs_disponibles() -> bool:
    """True si le terminal sait afficher les couleurs ANSI."""
    res = False
    if not os.environ.get("NO_COLOR") and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")
        res = True
    return res


def fg(c: tuple) -> str:
    """Code ANSI pour la couleur du texte."""
    return f"\033[38;2;{c[0]};{c[1]};{c[2]}m"


def bg(c: tuple) -> str:
    """Code ANSI pour la couleur du fond."""
    return f"\033[48;2;{c[0]};{c[1]};{c[2]}m"


RESET = "\033[0m"


def _est_eclair(x: int, y: int, phase: int) -> bool:
    """Détermine si un pixel fait partie d'un éclair ponctuel selon la phase."""
    # Éclair principal sur certaines phases (ex. : phases 5..7 et 21..23)
    if (phase % 16) in (5, 6, 21, 22):
        x_base = 44 if (phase % 16) in (5, 6) else 22
        if 7 <= y <= 18:
            x_eclair = x_base + (y - 7) // 2 + ((y + phase) % 2)
            if x == x_eclair or (y in (11, 14) and x == x_eclair + 1):
                return True
    return False


def construire_grille(phase: int) -> list:
    """Génère une grille animée de 72 x 36 pixels : pluie, vagues et éclairs."""
    hauteur = len(FOND)
    largeur = len(FOND[0])
    grille = []

    eclair_actif = (phase % 16) in (5, 6, 21, 22)

    for y in range(hauteur):
        ligne = []
        ligne_fond = FOND[y]

        for x in range(largeur):
            pixel = int(ligne_fond[x]) if x < len(ligne_fond) else 0

            # Lueur d'éclair dans le ciel et sur l'eau
            if eclair_actif and y < 34:
                if pixel == 0 and (x + y * 5 + phase) % 19 == 0:
                    pixel = 5
                elif pixel == 2 and (x + phase * 3) % 11 == 0:
                    pixel = 5

            # Vagues agitées et crêtes d'écume (lignes 16..33)
            if 16 <= y <= 33:
                creux = ((x + phase * 4) % 10) < 4
                vague_principale = 18 + (1 if ((x + phase * 2) % 8) < 4 else -1)
                if y == vague_principale:
                    pixel = 3
                elif y > 19 and (y + phase * 2) % 6 == 0 and creux:
                    pixel = 3

            # Pluie oblique qui tombe de haut en bas vers la gauche
            if y < 34:
                decalage_x = (x + y * 2 + phase * 5) % 11
                decalage_y = (y + phase * 3) % 7
                if decalage_x == 0 and decalage_y in (0, 1):
                    pixel = 4

            # Éclair net par-dessus la pluie
            if _est_eclair(x, y, phase):
                pixel = 5

            ligne.append(pixel)

        grille.append(ligne)

    return grille


def rendre_image(grille: list) -> list:
    """Convertit la grille de pixels en lignes ANSI avec '▀'."""
    largeur = len(grille[0])
    lignes = []
    for y in range(0, len(grille), 2):
        haut = grille[y]
        bas = grille[y + 1]
        ligne = ""
        for x in range(largeur):
            ligne += fg(PALETTE[haut[x]]) + bg(PALETTE[bas[x]]) + "▀"
        lignes.append(ligne + RESET)
    return lignes


def ascii_tempete(cycles: int = 36, delai: float = 0.08) -> None:
    """Affiche la scène animée de tempête."""
    if not couleurs_disponibles():
        print(VERSION_SIMPLE)
        return

    commande_effacer = "cls" if os.name == "nt" else "clear"
    for phase in range(cycles):
        os.system(commande_effacer)
        lignes = rendre_image(construire_grille(phase))
        print()
        print("\n".join(lignes), flush=True)
        time.sleep(delai)
    print()


if __name__ == "__main__":
    ascii_tempete()