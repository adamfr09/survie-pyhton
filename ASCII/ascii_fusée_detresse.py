"""
ascii_fusee_detresse : animation d'une fusée de détresse qui s'élève
au-dessus de la plage et produit une grosse explosion de lumière à la fin.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys
import time

# Couleurs (R, V, B) :
# 0 = ciel nocturne, 1 = mer sombre, 2 = vague / écume, 3 = sable de plage,
# 4 = lueur orange / traînée, 5 = rouge / rougeoiement vif,
# 6 = jaune / lumière vive, 7 = blanc éclatant (explosion de lumière)
PALETTE: list[tuple[int, int, int]] = [
    (12, 18, 38),
    (16, 44, 82),
    (92, 178, 206),
    (186, 152, 98),
    (235, 118, 42),
    (232, 52, 48),
    (255, 214, 86),
    (255, 252, 232),
]

LARGEUR: int = 72
HAUTEUR: int = 36  # 18 lignes dans le terminal avec '▀'

FRAMES_SIMPLE: list[str] = [
    """
                                     .
                                     |
  ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~|~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
  ...................................*......................................
""",
    """
                                     *
                                     :
                                     .
  ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
  ..........................................................................
""",
    """
                                 \\   |   /
                                  .  *  .
                               --  (***)  --
                                  '  *  '
                                 /   |   \\
  ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
""",
    """
                             \\    \\  |  /    /
                               .  .  *  .  .
                           ----  (***.***)  ----
                               .  .  *  .  .
                             /    /  |  \\    \\
  ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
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


def construire_grille(phase: int, total_phases: int) -> list[list[int]]:
    """Construit la grille 72 x 36 pour la montée de la fusée puis l'explosion finale."""
    grille: list[list[int]] = []
    fusee_x: int = LARGEUR // 2
    debut_explosion: int = total_phases - 7

    # La fusée monte de y=29 vers y=8 avant d'exploser
    montee_max: max_y = 29
    fin_montee_y: int = 8
    if phase < debut_explosion:
        ratio_montee: float = phase / max(1, debut_explosion - 1)
        fusee_y: int = int(montee_max - ratio_montee * (montee_max - fin_montee_y))
    else:
        fusee_y = fin_montee_y

    en_explosion: bool = phase >= debut_explosion
    rayon_explosion: float = (
        1.5 + ((phase - debut_explosion) / max(1, total_phases - debut_explosion - 1)) * 13.5
        if en_explosion
        else 0.0
    )

    for y in range(HAUTEUR):
        ligne: list[int] = []
        for x in range(LARGEUR):
            # Base : ciel (0), mer (1), écume (2), plage de sable (3)
            if y < 22:
                pixel: int = 0
            elif y < 28:
                pixel = 2 if (y == 27 and (x + phase) % 3 == 0) else 1
            else:
                pixel = 3 if (x + y * 2) % 9 != 0 else 2

            # Traînée et tête de la fusée pendant la montée
            if not en_explosion:
                if x == fusee_x and y == fusee_y:
                    pixel = 7
                elif x == fusee_x and fusee_y < y <= min(29, fusee_y + 6):
                    ecart: int = y - fusee_y
                    if ecart <= 2:
                        pixel = 6
                    elif ecart <= 4:
                        pixel = 5
                    else:
                        pixel = 4
                elif abs(x - fusee_x) == 1 and fusee_y < y <= min(29, fusee_y + 3):
                    pixel = 4
            else:
                # Grosse explosion de lumière qui illumine le ciel et se reflète sur l'eau
                dx: float = float(x - fusee_x)
                dy: float = float(y - fusee_y) * 1.6
                dist: float = (dx * dx + dy * dy) ** 0.5
                rayons: bool = (abs(int(dx)) == abs(int(dy))) or (abs(dx) < 1.0) or (abs(dy) < 1.0)

                if dist <= rayon_explosion * 0.35:
                    pixel = 7
                elif dist <= rayon_explosion * 0.65:
                    pixel = 6 if (x + y + phase) % 2 == 0 else 7
                elif dist <= rayon_explosion:
                    pixel = 5 if rayons else (4 if (x + y) % 2 == 0 else 6)
                elif y >= 22 and y < 28 and abs(x - fusee_x) <= int(rayon_explosion * 0.8):
                    # Reflet de la lueur sur la mer
                    if (x + y + phase) % 2 == 0:
                        pixel = 6 if dist < rayon_explosion * 1.4 else 4

            ligne.append(pixel)
        grille.append(ligne)

    return grille


def rendre_fusee(grille: list[list[int]]) -> list[str]:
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


def ascii_fusee_detresse(cycles: int = 26, delai: float = 0.08) -> None:
    """Joue l'animation de la fusée de détresse et de son explosion finale."""
    if not couleurs_disponibles():
        for i in range(len(FRAMES_SIMPLE)):
            if i > 0:
                print("\033[6A", end="")
            print(FRAMES_SIMPLE[i])
            time.sleep(0.28)
        return

    print()
    nb_lignes: int = HAUTEUR // 2
    for phase in range(cycles):
        grille: list[list[int]] = construire_grille(phase, cycles)
        lignes: list[str] = rendre_fusee(grille)
        if phase > 0:
            print(f"\033[{nb_lignes}A", end="")
        print("\n".join(lignes))
        time.sleep(delai)
    print()


if __name__ == "__main__":
    ascii_fusee_detresse()