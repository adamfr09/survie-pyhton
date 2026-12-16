"""
ascii_vue_hauteur_horizon : vue fixe depuis le sommet de l'île avec une large
vue dégagée vers l'horizon, encadrée d'arbres sur les côtés et d'un point haut
bien visible de loin.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys

# Couleurs (R, V, B) :
# 0 = ciel bleu, 1 = nuages / horizon clair, 2 = mer lointaine, 3 = reflets sur l'eau,
# 4 = feuillage sombre / roche sombre, 5 = feuillage clair / pente dorée / repère,
# 6 = herbes hautes / sommet de l'île
PALETTE: list[tuple[int, int, int]] = [
    (46, 88, 152),
    (196, 214, 232),
    (36, 98, 158),
    (76, 152, 204),
    (26, 68, 38),
    (124, 152, 62),
    (148, 166, 70),
]

LARGEUR: int = 72
HAUTEUR: int = 36  # 18 lignes dans le terminal avec '▀'

VERSION_SIMPLE: str = """
    /\\         .  ~   .        .     ~      .       .    ~         /\\
   /  \\    ~~     .      ~~     .       ~~     .      ~~     ~~   /  \\
  /    \\ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ /    \\
 /      \\  --  --   --    --    --    --    --    --   --    --  /      \\
/________\\   \\/   \\/    \\/    \\/    \\/    \\/    \\/    \\/   \\/   \\/ /________\\
  |    |   /  \\ /  \\  /  \\  /  \\  /  \\  /  \\  /  \\  /  \\  /  \\ |    |
  |    |  /____/____\\/____\\/____\\/____\\/____\\/____\\/____\\/____\\|    |
  |    |  |______________________________________________________|    |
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


def _est_arbre_gauche(x: int, y: int) -> int:
    """Retourne l'indice de couleur (4 ou 5) si (x, y) est sur l'arbre gauche, sinon -1."""
    if y > 22:
        return -1
    bord_droit: int = 15 - (y // 5) + ((y * 3 + x) % 3) - 1
    if x <= bord_droit:
        if (x + y * 2) % 4 == 0:
            return 5
        return 4
    return -1


def _est_arbre_droit(x: int, y: int) -> int:
    """Retourne l'indice de couleur (4 ou 5) si (x, y) est sur l'arbre droit, sinon -1."""
    if y > 24:
        return -1
    bord_gauche: int = 56 + (y // 4) - ((y * 5 + x) % 3)
    if x >= bord_gauche:
        if (x * 2 + y) % 4 == 0:
            return 5
        return 4
    return -1


def construire_grille() -> list[list[int]]:
    """Construit la grille 72 x 36 de la vue en hauteur vers l'horizon."""
    grille: list[list[int]] = []

    for y in range(HAUTEUR):
        ligne: list[int] = []
        for x in range(LARGEUR):
            if y < 11:
                nuage: bool = ((x + y * 5) % 19 < 4) and (y in (2, 3, 7, 8))
                pixel: int = 1 if nuage else 0
            elif y < 15:
                pixel = 1 if (y == 14 or (x + y * 3) % 7 != 0) else 0
            elif y < 21:
                if (x + y * 3) % 9 == 0 and y in (16, 19):
                    pixel = 3
                else:
                    pixel = 2
            elif y < 26:
                vague_pente: int = 22 + ((x // 8) % 2) - ((y + x // 5) % 2)
                if y < vague_pente:
                    pixel = 5 if (x + y) % 3 != 0 else 6
                else:
                    pixel = 6 if (x * 2 + y) % 3 != 0 else 5
            else:
                brin_haut: int = 26 + ((x * 3 + y) % 3)
                if y < brin_haut:
                    pixel = 6
                elif (x + y * 2) % 5 == 0:
                    pixel = 5
                else:
                    pixel = 6

            arbre_g: int = _est_arbre_gauche(x, y)
            if arbre_g != -1:
                pixel = arbre_g

            arbre_d: int = _est_arbre_droit(x, y)
            if arbre_d != -1:
                pixel = arbre_d

            ligne.append(pixel)
        grille.append(ligne)

    return grille


def rendre_vue_hauteur_horizon() -> list[str]:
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


def ascii_vue_hauteur_horizon() -> None:
    """Affiche une vue dégagée en hauteur vers l'horizon depuis l'île."""
    if not couleurs_disponibles():
        print(VERSION_SIMPLE)
        return

    print()
    print("\n".join(rendre_vue_hauteur_horizon()))
    print()


if __name__ == "__main__":
    ascii_vue_hauteur_horizon()