"""
ascii_nuit_ile : vue nocturne depuis le haut de l'île avec étoiles,
lune, reflet sur l'eau et silhouettes des arbres / rochers au premier plan.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys

# Couleurs (R, V, B) :
# 0 = ciel nocturne profond, 1 = étoiles / lueur de lune, 2 = lune brillante,
# 3 = mer nocturne, 4 = reflet de la lune sur l'eau,
# 5 = silhouettes sombres des arbres / rochers, 6 = herbes / rebord de l'île de nuit
PALETTE: list[tuple[int, int, int]] = [
    (10, 16, 34),
    (175, 195, 228),
    (244, 246, 255),
    (14, 38, 74),
    (128, 168, 214),
    (18, 34, 28),
    (36, 62, 44),
]

LARGEUR: int = 72
HAUTEUR: int = 36  # 18 lignes dans le terminal avec '▀'

VERSION_SIMPLE: str = """
    /\\             *        .       ( )         *        .         /\\
   /  \\      .         *           .-.     .         *            /  \\
  /    \\         *         .      (   )         *         .      /    \\
 /      \\  .          *            '-'    .          *          /      \\
/________\\  ~ ~  ~ ~  ~ ~  ~ ~  ~ ~  |  ~ ~  ~ ~  ~ ~  ~ ~  ~  /________\\
  |    |      ~~    ~~    ~~    ~~  .|:  ~~    ~~    ~~    ~~   |    |
  |    |   \\/   \\/    \\/    \\/    \\/ :|   \\/    \\/    \\/    \\/   |    |
  |    |  /  \\ /  \\  /  \\  /  \\  /  :|  /  \\  /  \\  /  \\ /  \\ |    |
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
    """Retourne l'indice de couleur (5 ou 6) si (x, y) est sur l'arbre gauche, sinon -1."""
    if y > 23:
        return -1
    bord_droit: int = 15 - (y // 5) + ((y * 3 + x) % 3) - 1
    if x <= bord_droit:
        if (x + y * 2) % 5 == 0:
            return 6
        return 5
    return -1


def _est_arbre_droit(x: int, y: int) -> int:
    """Retourne l'indice de couleur (5 ou 6) si (x, y) est sur l'arbre droit, sinon -1."""
    if y > 24:
        return -1
    bord_gauche: int = 56 + (y // 4) - ((y * 5 + x) % 3)
    if x >= bord_gauche:
        if (x * 2 + y) % 5 == 0:
            return 6
        return 5
    return -1


def construire_grille() -> list[list[int]]:
    """Construit la grille 72 x 36 de la vue nocturne depuis l'île."""
    grille: list[list[int]] = []
    lune_x: int = 44
    lune_y: int = 6

    for y in range(HAUTEUR):
        ligne: list[int] = []
        for x in range(LARGEUR):
            dx: int = x - lune_x
            dy: int = (y - lune_y) * 2
            dist2: int = dx * dx + dy * dy

            if y < 16:
                # Ciel nocturne, lune et petites étoiles
                if dist2 <= 9:
                    pixel: int = 2
                elif dist2 <= 25:
                    pixel = 1
                elif ((x * 7 + y * 13) % 29 == 0) and (y not in (1, 14)):
                    pixel = 1
                else:
                    pixel = 0
            elif y < 24:
                # Océan nocturne avec reflet de la lune aligné sous `lune_x`
                ecart_lune: int = abs(x - lune_x)
                largeur_reflet: int = 1 + ((y - 16) // 2) + (y % 2)
                if ecart_lune <= largeur_reflet and (x + y) % 2 == 0:
                    pixel = 4
                elif (x + y * 3) % 11 == 0 and y in (17, 20, 22):
                    pixel = 4
                else:
                    pixel = 3
            else:
                # Haut de l'île au premier plan : pente sombre et herbes nocturnes
                brin_haut: int = 24 + ((x * 3 + y) % 4)
                if y < brin_haut:
                    pixel = 6
                elif (x + y * 2) % 4 == 0:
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


def rendre_nuit_ile() -> list[str]:
    """Convertit la grille nocturne en lignes ANSI avec '▀'."""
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


def ascii_nuit_ile() -> None:
    """Affiche une vue nocturne dégagée depuis l'île."""
    if not couleurs_disponibles():
        print(VERSION_SIMPLE)
        return

    print()
    print("\n".join(rendre_nuit_ile()))
    print()


if __name__ == "__main__":
    ascii_nuit_ile()

