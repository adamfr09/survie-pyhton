"""
ascii_i_coeur_imami : écran fixe avec 'I', un cœur rouge et 'IMAMI'
en gros caractères bloc dans le terminal.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys

# Couleurs (R, V, B) :
# 0 = fond sombre, 1 = texte principal clair, 2 = ombrage / relief du texte,
# 3 = contour / lueur du cœur, 4 = cœur rouge vif, 5 = reflet du cœur
PALETTE: list[tuple[int, int, int]] = [
    (16, 20, 32),
    (238, 242, 250),
    (118, 132, 162),
    (148, 22, 34),
    (232, 44, 58),
    (255, 138, 148),
]

LARGEUR: int = 72
HAUTEUR: int = 36  # 18 lignes dans le terminal avec '▀'

# Lettres / motifs en grille 5x7
GLYPH_I: list[str] = [
    "11111",
    "..1..",
    "..1..",
    "..1..",
    "..1..",
    "..1..",
    "11111",
]

GLYPH_COEUR: list[str] = [
    ".44.44.",
    "4544444",
    "4444444",
    ".44444.",
    "..444..",
    "...4...",
    ".......",
]

GLYPH_M: list[str] = [
    "1...1",
    "11.11",
    "1.1.1",
    "1...1",
    "1...1",
    "1...1",
    "1...1",
]

GLYPH_A: list[str] = [
    ".111.",
    "1...1",
    "1...1",
    "11111",
    "1...1",
    "1...1",
    "1...1",
]

VERSION_SIMPLE: str = """
  ======================================================================

         .---.       .:::.     .:::.      ___  __  __    _    __  __  ___
           |        :::::::   :::::::    |_ _||  \\/  |  / \\  |  \\/  ||_ _|
           |        :::::::: :::::::::    | | | |\\/| | / _ \\ | |\\/| | | |
           |        :::::::::::::: :::    | | | |  | |/ ___ \\| |  | | | |
         '---'       ::::::::::::::::    |___||_|  |_/_/   \\_\\_|  |_||___|
                      ::::::::::::::
                        ::::::::::
                          ::::::
                            ::

  ======================================================================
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


def _dessiner_motif(
    grille: list[list[int]],
    motif: list[str],
    x0: int,
    y0: int,
    echelle_x: int = 1,
    echelle_y: int = 1,
) -> None:
    """Colle un motif texte dans la grille aux coordonnées (x0, y0)."""
    hauteur_grille: int = len(grille)
    largeur_grille: int = len(grille[0])

    for r_idx, ligne in enumerate(motif):
        for c_idx, ch in enumerate(ligne):
            if ch == ".":
                continue
            val: int = int(ch)
            for dy in range(echelle_y):
                for dx in range(echelle_x):
                    px: int = x0 + c_idx * echelle_x + dx
                    py: int = y0 + r_idx * echelle_y + dy
                    if 0 <= px < largeur_grille and 0 <= py < hauteur_grille:
                        # Ajoute un léger relief sous les lettres blanches
                        if val == 1 and dy == echelle_y - 1 and py + 1 < hauteur_grille:
                            if grille[py + 1][px] == 0:
                                grille[py + 1][px] = 2
                        grille[py][px] = val


def construire_grille() -> list[list[int]]:
    """Construit la grille 72 x 36 affichant 'I ♥ IMAMI'."""
    grille: list[list[int]] = [[0 for _ in range(LARGEUR)] for _ in range(HAUTEUR)]

    # Ligne supérieure : "I" à gauche, gros cœur rouge au centre
    _dessiner_motif(grille, GLYPH_I, x0=13, y0=4, echelle_x=1, echelle_y=1)
    _dessiner_motif(grille, GLYPH_COEUR, x0=31, y0=3, echelle_x=2, echelle_y=1)

    # Ligne inférieure : "IMAMI" centré en dessous
    mot_imami: list[tuple[str, int]] = [
        ("I", 16),
        ("M", 23),
        ("A", 30),
        ("M", 37),
        ("I", 44),
    ]
    for lettre, pos_x in mot_imami:
        if lettre == "I":
            _dessiner_motif(grille, GLYPH_I, x0=pos_x, y0=17, echelle_x=1, echelle_y=2)
        elif lettre == "M":
            _dessiner_motif(grille, GLYPH_M, x0=pos_x, y0=17, echelle_x=1, echelle_y=2)
        elif lettre == "A":
            _dessiner_motif(grille, GLYPH_A, x0=pos_x, y0=17, echelle_x=1, echelle_y=2)

    return grille


def rendre_i_coeur_imami() -> list[str]:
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


def ascii_i_coeur_imami() -> None:
    """Affiche 'I ♥ IMAMI' dans le terminal."""
    if not couleurs_disponibles():
        print(VERSION_SIMPLE)
        return

    print()
    print("\n".join(rendre_i_coeur_imami()))
    print()


if __name__ == "__main__":
    ascii_i_coeur_imami()