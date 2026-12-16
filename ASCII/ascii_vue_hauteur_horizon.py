"""
ascii_vue_hauteur_horizon : vue dégagée en hauteur vers l'horizon,
encadrée d'arbres sur les côtés avec landes, herbes hautes et mer au loin.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys

# Couleurs (R, V, B) :
# 0 = ciel bleu, 1 = nuages / brume claire d'horizon, 2 = eau lointaine,
# 3 = feuillage sombre des arbres, 4 = feuillage clair des arbres,
# 5 = pente / lande vert-doré, 6 = herbes hautes / rebord en hauteur
PALETTE: list[tuple[int, int, int]] = [
    (48, 92, 156),
    (196, 214, 232),
    (44, 108, 168),
    (24, 66, 36),
    (68, 128, 54),
    (124, 152, 62),
    (152, 168, 72),
]

LARGEUR: int = 72
HAUTEUR: int = 36  # 18 lignes dans le terminal avec '▀'

VERSION_SIMPLE: str = """
    /\\                                                                /\\
   /  \\        .  ~   .        .     ~      .       .    ~         /  \\
  /    \\   ~~     .      ~~     .       ~~     .      ~~     ~~   /    \\
 /      \\  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~  /      \\
/________\\  --  --   --    --    --    --    --    --    --   --  /________\\
  |    |    \\/   \\/    \\/    \\/    \\/    \\/    \\/    \\/    \\/   \\/   |    |
  |    |   /  \\ /  \\  /  \\  /  \\  /  \\  /  \\  /  \\  /  \\  /  \\ /  \\ |    |
  |    |  /____/____\\/____\\/____\\/____\\/____\\/____\\/____\\/____\\/____\\|    |
  |    |  |                                                         |    |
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
    """Retourne l'indice de couleur (3 ou 4) si (x, y) est sur l'arbre gauche, sinon -1."""
    if y > 22:
        return -1
    # Silhouette irrégulière de conifère à gauche
    bord_droit: int = 15 - (y // 5) + ((y * 3 + x) % 3) - 1
    if x <= bord_droit:
        if (x + y * 2) % 4 == 0:
            return 4
        return 3
    return -1


def _est_arbre_droit(x: int, y: int) -> int:
    """Retourne l'indice de couleur (3 ou 4) si (x, y) est sur l'arbre droit, sinon -1."""
    if y > 24:
        return -1
    # Silhouette irrégulière d'arbre à droite
    bord_gauche: int = 56 + (y // 4) - ((y * 5 + x) % 3)
    if x >= bord_gauche:
        if (x * 2 + y) % 4 == 0:
            return 4
        return 3
    return -1


def construire_grille() -> list[list[int]]:
    """Construit la grille 72 x 36 de la vue en hauteur vers l'horizon."""
    grille: list[list[int]] = []

    for y in range(HAUTEUR):
        ligne: list[int] = []
        for x in range(LARGEUR):
            # Base : ciel supérieur bleu (0), nuages/brume d'horizon (1), eau (2), landes (5), herbes hautes (6)
            if y < 11:
                # Quelques nuages légers en altitude
                motif_nuage: bool = ((x + y * 5) % 19 < 4) and (y in (2, 3, 7, 8))
                pixel: int = 1 if motif_nuage else 0
            elif y < 15:
                # Brume claire juste au-dessus de l'horizon
                pixel = 1 if (y == 14 or (x + y * 3) % 7 != 0) else 0
            elif y < 18:
                # Bande d'eau lointaine à l'horizon
                pixel = 2
            elif y < 25:
                # Pente / lande en contrebas avec touches vertes et dorées
                vague_pente: int = 21 + ((x // 8) % 2) - ((y + x // 5) % 2)
                if y < vague_pente:
                    pixel = 5 if (x + y) % 3 != 0 else 6
                else:
                    pixel = 6 if (x * 2 + y) % 3 != 0 else 5
            else:
                # Premier plan en hauteur : herbes hautes et rebord d'altitude
                brin_haut: int = 25 + ((x * 3 + y) % 4)
                if y < brin_haut:
                    pixel = 6
                else:
                    pixel = 5 if (x + y) % 5 == 0 else 6

            # Superposition des arbres sur les côtés
            arbre_g: int = _est_arbre_gauche(x, y)
            if arbre_g != -1:
                pixel = arbre_g

            arbre_d: int = _est_arbre_droit(x, y)
            if arbre_d != -1:
                pixel = arbre_d

            ligne.append(pixel)
        grille.append(ligne)

    return grille


def rendre_vue() -> list[str]:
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
    """Affiche une vue dégagée en hauteur vers l'horizon."""
    if not couleurs_disponibles():
        print(VERSION_SIMPLE)
        return

    print()
    print("\n".join(rendre_vue()))
    print()


if __name__ == "__main__":
    ascii_vue_hauteur_horizon()