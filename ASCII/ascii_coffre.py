"""
ascii_coffre : vue fixe d'un coffre en bois renforcé de ferrures et d'une serrure.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys

# Couleurs (R, V, B) :
# 0 = fond sombre, 1 = bois foncé / ombre, 2 = bois moyen (planches),
# 3 = bois clair / arête, 4 = métal sombre (ferrures), 5 = métal clair / reflets,
# 6 = serrure / doré
PALETTE: list[tuple[int, int, int]] = [
    (16, 20, 30),
    (74, 40, 20),
    (128, 76, 38),
    (176, 116, 62),
    (68, 74, 86),
    (142, 152, 168),
    (226, 182, 72),
]

LARGEUR: int = 72
HAUTEUR: int = 36  # 18 lignes dans le terminal avec '▀'

VERSION_SIMPLE: str = """
                    .--------------------------------.
                   /  []       |          |       []  \\
                  +------------+----------+------------+
                  |  []        |   [  ]   |        []  |
                  |            |   (  )   |            |
                  +------------+----------+------------+
"""


def couleurs_disponibles() -> bool:
    """True si le terminal sait afficher les couleurs ANSI."""
    res: bool = False
    if not os.environ.get("NO_COLOR") and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")
        res = True
    return res


def fg(c: tuple[int, int, int]) -> str:
    """Code ANSI pour la couleur du texte."""
    return f"\033[38;2;{c[0]};{c[1]};{c[2]}m"


def bg(c: tuple[int, int, int]) -> str:
    """Code ANSI pour la couleur du fond."""
    return f"\033[48;2;{c[0]};{c[1]};{c[2]}m"


RESET: str = "\033[0m"


def construire_grille() -> list[list[int]]:
    """Construit la grille 72 x 36 représentant un coffre fermé."""
    grille: list[list[int]] = [[0 for _ in range(LARGEUR)] for _ in range(HAUTEUR)]

    # Dimensions du coffre centré
    x_gauche: int = 16
    x_droite: int = 55
    y_couvercle_haut: int = 8
    y_jonction: int = 18
    y_bas: int = 29

    # Corps du coffre (couvercle arrondi + base rectangulaire)
    for y in range(y_couvercle_haut, y_bas + 1):
        for x in range(x_gauche, x_droite + 1):
            # Légère courbure aux coins supérieurs du couvercle
            if y == y_couvercle_haut and (x in (x_gauche, x_droite)):
                continue
            if y == y_couvercle_haut + 1 and (x in (x_gauche - 1, x_droite + 1)):
                continue

            # Planches horizontales et relief du bois
            if y < y_jonction:
                if y == y_couvercle_haut:
                    pixel: int = 3
                elif y % 3 == 0:
                    pixel = 1
                else:
                    pixel = 2
            elif y == y_jonction:
                pixel = 1
            else:
                if y == y_bas:
                    pixel = 1
                elif y % 4 == 0:
                    pixel = 1
                elif x < x_gauche + 3 or y > y_bas - 2:
                    pixel = 1
                else:
                    pixel = 2 if (x + y) % 5 != 0 else 3

            grille[y][x] = pixel

    # Bandes métalliques verticales et coins renforcés
    bandes_x: tuple[int, int, int] = (x_gauche + 3, 35, x_droite - 3)
    for y in range(y_couvercle_haut + 1, y_bas + 1):
        for bx in bandes_x:
            grille[y][bx - 1] = 4
            grille[y][bx] = 5 if y % 4 != 0 else 4
            grille[y][bx + 1] = 4

    # Coins et bordure supérieure renforcés
    for x in range(x_gauche + 1, x_droite):
        grille[y_couvercle_haut][x] = 5 if x % 2 == 0 else 4
        grille[y_jonction][x] = 4

    # Plaque et trou de serrure dorés au centre
    for y in range(16, 23):
        for x in range(33, 39):
            grille[y][x] = 6 if (y not in (16, 22) or x not in (33, 38)) else 4
    grille[18][35] = 1
    grille[18][36] = 1
    grille[19][35] = 1
    grille[19][36] = 1
    grille[20][35] = 1
    grille[20][36] = 1

    # Légère ombre portée sous le coffre
    for x in range(x_gauche + 2, x_droite):
        grille[y_bas + 1][x] = 1

    return grille


def rendre_coffre() -> list[str]:
    """Convertit la grille en lignes ANSI avec '▀'."""
    grille: list[list[int]] = construire_grille()
    lignes: list[str] = []
    for y in range(0, HAUTEUR - 1, 2):
        haut: list[int] = grille[y]
        bas: list[int] = grille[y + 1]
        ligne: str = ""
        for x in range(LARGEUR):
            ligne += fg(PALETTE[haut[x]]) + bg(PALETTE[bas[x]]) + "▀"
        lignes.append(ligne + RESET)
    return lignes


def ascii_coffre() -> None:
    """Affiche un coffre en bois renforcé dans le terminal."""
    if not couleurs_disponibles():
        print(VERSION_SIMPLE)
        return

    print()
    print("\n".join(rendre_coffre()))
    print()


if __name__ == "__main__":
    ascii_coffre()