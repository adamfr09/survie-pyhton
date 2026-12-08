import os
import sys
import time

# Couleurs (R, V, B) :
# 0 = ciel d'orage, 1 = mer agitée / nuage sombre, 2 = écume / vague / pluie,
# 3 = sable clair, 4 = sable humide / ombre, 5 = brume / gerbe,
# 6 = sable foncé, 7 = éclair
PALETTE = [
    (12, 16, 28),
    (16, 46, 78),
    (168, 226, 246),
    (176, 152, 108),
    (118, 96, 60),
    (92, 154, 186),
    (88, 70, 42),
    (255, 248, 170),
]

# Fond de base (72 colonnes x 36 lignes -> 18 lignes dans le terminal)
FOND = [
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "333333333333333333333333333333333333333333333333333333333333333333333333",
    "333333333333333333333333333333333333333333333333333333333333333333333333",
    "333333333333333333333333333333333333333333333333333333333333333333333333",
    "333333333333333333333333333333333333333333333333333333333333333333333333",
    "444444444444444444444444444444444444444444444444444444444444444444444444",
    "444444444444444444444444444444444444444444444444444444444444444444444444",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
    "111111111111111111111111111111111111111111111111111111111111111111111111",
]

VERSION_SIMPLE = """
  *  /  *   /   *   /   *   /   *   /   *   /   *   /   *   /   *   /   *
    /   *   /   *   /   *   /   *   /   *   /   *   /   *   /   *   /   *
  ========================================================================
   ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
   ~ ~ ^ ~ ~ ~ ~ ~ ^ ~ ~ ~ ~ ~ ~ ~ ^ ~ ~ ~ ~ ~ ~ ~ ^ ~ ~ ~ ~ ~ ~ ~ ^ ~ ~ ~
"""

# Coordonnées (x, y) d'un éclair zigzagant dans le ciel d'orage
ECLAIR = [
    (46, 0),
    (45, 1),
    (44, 2),
    (45, 3),
    (43, 4),
    (42, 5),
    (41, 6),
    (42, 7),
    (40, 8),
    (39, 9),
    (38, 10),
    (37, 11),
]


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
ECRAN_ALTERNATIF_ON = "\033[?1049h\033[?25l"
ECRAN_ALTERNATIF_OFF = "\033[?25h\033[?1049l"
CURSEUR_HAUT = "\033[H\033[J"


def construire_grille(phase: int) -> list:
    """Construit une grille animée de 72 x 36 pixels d'une tempête sur la plage."""
    hauteur = len(FOND)
    largeur = len(FOND[0])
    grille = []

    eclair_actif = (phase % 18) in (0, 1, 2)
    points_eclair = set(ECLAIR) if eclair_actif else set()

    avance_vague = (
        int(3.0 + 3.0 * ((phase % 8) / 7.0))
        if (phase % 16) < 8
        else int(3.0 + 3.0 * (1.0 - ((phase - 8) % 8) / 7.0))
    )

    for y in range(hauteur):
        ligne = []
        ligne_fond = FOND[y]

        for x in range(largeur):
            pixel = int(ligne_fond[x]) if x < len(ligne_fond) else 1

            # Nuages sombres et rafales de pluie diagonale dans le ciel (lignes 0..11)
            if y < 12:
                if (x + y * 2 + phase * 3) % 19 == 0:
                    pixel = 1
                if ((x + y * 2 + phase * 5) % 13 == 0) and ((x + phase) % 3 == 0):
                    pixel = 2
                if (x, y) in points_eclair:
                    pixel = 7

            # Sable humide / détrempé et grain (lignes 12..17)
            if pixel == 3 and (x + y * 3 + phase) % 7 == 0:
                pixel = 4
            if pixel == 4 and (x + y * 3) % 13 == 0:
                pixel = 6
            if pixel == 4 and (x + y * 2 + phase * 4) % 15 == 0:
                pixel = 2

            # Vagues agitées et embruns dans l'eau (lignes 18..35)
            if y >= 18:
                creux = (x + phase * 5) % 9 < 4
                front_vague = 18 + avance_vague + ((x + phase * 3) % 5) - 2
                if y <= front_vague and (x + y + phase * 2) % 2 == 0:
                    pixel = 2
                elif y == front_vague + 1 or (y > 21 and (y + phase * 2) % 5 == 0 and creux):
                    pixel = 2
                elif (x + y * 3 + phase * 4) % 11 == 0 and y > 19:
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


def ascii_tempete(cycles: int = 48, delai: float = 0.08) -> None:
    """Affiche la scène animée d'une tempête sur la plage sans effacer l'historique."""
    if not couleurs_disponibles():
        print(VERSION_SIMPLE)
        return

    sys.stdout.write(ECRAN_ALTERNATIF_ON)
    sys.stdout.flush()
    try:
        for phase in range(cycles):
            lignes = rendre_image(construire_grille(phase))
            sys.stdout.write(CURSEUR_HAUT + "\n" + "\n".join(lignes) + "\n")
            sys.stdout.flush()
            time.sleep(delai)
    finally:
        sys.stdout.write(ECRAN_ALTERNATIF_OFF)
        sys.stdout.flush()


if __name__ == "__main__":
    ascii_tempete()