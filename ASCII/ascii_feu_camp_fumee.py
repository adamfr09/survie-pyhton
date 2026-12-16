"""
ascii_feu_camp_fumee : animation d'un gros feu de camp avec des flammes
qui dansent et une fumée qui s'élève progressivement haut dans le ciel.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys
import time

# Couleurs (R, V, B) :
# 0 = ciel nocturne, 1 = fumée sombre, 2 = fumée claire / cendre,
# 3 = sol / terre, 4 = bûches / bois, 5 = rouge / braises,
# 6 = orange / flamme, 7 = jaune-blanc / cœur ardent
PALETTE: list[tuple[int, int, int]] = [
    (12, 18, 34),
    (74, 82, 96),
    (138, 148, 164),
    (44, 34, 26),
    (86, 48, 26),
    (224, 58, 32),
    (252, 148, 38),
    (255, 236, 128),
]

LARGEUR: int = 72
HAUTEUR: int = 36  # 18 lignes dans le terminal avec '▀'

FRAMES_SIMPLE: list[str] = [
    """
                                     . ( )
                                   (  )  .
                                  .  ( )
                                    (  )
                                    /\\/\\
                                   //  \\\\
                                  (( () ))
                                 ==/====\\==
""",
    """
                                   ( )  .
                                 .  (  )
                                   ( )   .
                                  . (  )
                                   \\/\\/
                                  //  \\\\
                                 (( () ))
                                 ==/====\\==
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


def fg(c: tuple[int, int, int]) -> str:
    """Code ANSI pour la couleur du texte."""
    return f"\033[38;2;{c[0]};{c[1]};{c[2]}m"


def bg(c: tuple[int, int, int]) -> str:
    """Code ANSI pour la couleur du fond."""
    return f"\033[48;2;{c[0]};{c[1]};{c[2]}m"


RESET: str = "\033[0m"


def _est_buche(x: int, y: int) -> int:
    """Retourne l'indice de couleur (4 ou 5) si (x, y) fait partie des bûches."""
    # Bûche inclinée vers la gauche
    if 29 <= y <= 31 and abs((x - 36) + (y - 30) * 2) <= 5:
        return 5 if (x + y) % 3 == 0 else 4
    # Bûche inclinée vers la droite
    if 29 <= y <= 31 and abs((x - 36) - (y - 30) * 2) <= 5:
        return 5 if (x * 2 + y) % 3 == 0 else 4
    # Bûche horizontale avant
    if 31 <= y <= 32 and 27 <= x <= 45:
        return 5 if (x + y) % 4 == 0 else 4
    return -1


def construire_grille(phase: int, total_phases: int) -> list[list[int]]:
    """Construit la grille 72 x 36 avec feu animé et fumée montante."""
    grille: list[list[int]] = []
    centre_x: int = LARGEUR // 2
    base_feu_y: int = 29

    # La fumée monte de plus en plus haut au fil des phases (de y=24 jusqu'à y=1)
    progression: float = (phase + 1) / max(1, total_phases)
    altitude_fumee: int = max(1, int(24 - progression * 23))

    for y in range(HAUTEUR):
        ligne: list[int] = []
        for x in range(LARGEUR):
            # Base : ciel (0) puis sol (3) en bas
            pixel: int = 3 if y >= 32 else 0

            # Colonne de fumée qui s'élève progressivement au-dessus du feu
            if altitude_fumee <= y < base_feu_y - 4:
                hauteur_relative: int = (base_feu_y - 4) - y
                derive_x: int = int(
                    3.0 * ((hauteur_relative * 0.25) - phase * 0.35)
                ) % 7 - 3
                centre_fumee: int = centre_x + derive_x
                demi_largeur_fumee: int = 2 + (hauteur_relative // 5)
                dx_fumee: int = abs(x - centre_fumee)
                bouffee: int = (x * 3 + y * 5 - phase * 4) % 7

                if dx_fumee <= demi_largeur_fumee and bouffee != 0:
                    # Plus la fumée monte et s'écarte, plus elle s'éclaircit ou se disperse
                    if dx_fumee <= max(1, demi_largeur_fumee - 1) and (x + y + phase) % 3 != 0:
                        pixel = 2 if (y + phase) % 4 == 0 else 1
                    elif (x + y * 2 + phase) % 2 == 0:
                        pixel = 1

            # Gros feu de camp animé (flammes hautes et larges)
            hauteur_flamme: int = 9 + ((x * 5 + phase * 3) % 4) - (abs(x - centre_x) // 3)
            sommet_flamme: int = base_feu_y - hauteur_flamme
            if sommet_flamme <= y <= 30:
                ecart_x: float = abs(x - centre_x) + (((y + phase * 2) % 3) - 1) * 0.7
                if y >= 27 and ecart_x <= 3.5:
                    pixel = 7
                elif y >= 24 and ecart_x <= 6.5:
                    pixel = 6 if (x + y + phase) % 5 != 0 else 7
                elif ecart_x <= hauteur_flamme * 0.75:
                    pixel = 5 if (y < sommet_flamme + 2 or (x + phase) % 3 == 0) else 6

            # Bûches au-dessus de la base du feu
            buche: int = _est_buche(x, y)
            if buche != -1:
                pixel = buche

            ligne.append(pixel)
        grille.append(ligne)

    return grille


def rendre_image(grille: list[list[int]]) -> list[str]:
    """Convertit la grille en lignes ANSI avec '▀'."""
    lignes: list[str] = []
    for y in range(0, HAUTEUR - 1, 2):
        haut: list[int] = grille[y]
        bas: list[int] = grille[y + 1]
        ligne: str = ""
        for x in range(LARGEUR):
            ligne += fg(PALETTE[haut[x]]) + bg(PALETTE[bas[x]]) + "▀"
        lignes.append(ligne + RESET)
    return lignes


def ascii_feu_camp_fumee(cycles: int = 32, delai: float = 0.10) -> None:
    """Joue l'animation du gros feu de camp avec fumée ascendante."""
    if not couleurs_disponibles():
        for i in range(len(FRAMES_SIMPLE)):
            if i > 0:
                print("\033[8A", end="")
            print(FRAMES_SIMPLE[i])
            time.sleep(0.22)
        return

    print()
    nb_lignes: int = HAUTEUR // 2
    for phase in range(cycles):
        grille: list[list[int]] = construire_grille(phase, cycles)
        lignes: list[str] = rendre_image(grille)
        if phase > 0:
            print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(delai)
    print()


if __name__ == "__main__":
    ascii_feu_camp_fumee()