"""
ascii_mer_rochers : animation d'une mer avec des vagues qui bougent
et quelques rochers au milieu.

Nécessite un terminal qui gère les couleurs ANSI (terminal Windows, VS Code,
Linux, macOS). Sinon (IDLE, Thonny...), une version texte simple est affichée.
"""

import os
import sys
import time

# Palette :
# 0 = ciel, 1 = eau foncée, 2 = eau moyenne, 3 = écume / crête de vague,
# 4 = rocher sombre, 5 = rocher moyen, 6 = reflet rocher
PALETTE: list[tuple[int, int, int]] = [
    (18, 28, 52),
    (20, 72, 126),
    (36, 128, 178),
    (155, 232, 245),
    (68, 72, 82),
    (108, 112, 122),
    (152, 156, 166),
]

LARGEUR: int = 72
HAUTEUR: int = 24  # 12 lignes dans le terminal avec '▀'

# Quelques rochers isolés au milieu de l'eau (72 colonnes x 24 lignes)
MASQUE_ROCHERS: list[str] = [
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "...................565.................................55...............",
    ".................4566544.............................45654..............",
    "...............4455555444..........................44555544............",
    "................444444444............................4444444............",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
    "........................................................................",
]

FRAMES_SIMPLE: list[str] = [
    """
    ~ ~     ~ ~       ~ ~       ~ ~     ~ ~       ~ ~     ~ ~
 ~~     ~~      ~~        ~~        ~~      ~~        ~~     ~~
                  .-'-.                               .-.
  ~~~  ~~  ~~~  .'  . '.  ~~~  ~~  ~~~  ~~  ~~~  .' . '.  ~~  ~~~
~~~~~~~~~~~~~~~'   o   '~~~~~~~~~~~~~~~~~~~~~~~~'   o   '~~~~~~~~~~~~~~~
  ~  ~~~  ~~      ~  ~~  ~  ~~      ~  ~~~  ~~      ~  ~~  ~  ~~~
""",
    """
  ~ ~     ~ ~       ~ ~       ~ ~     ~ ~       ~ ~     ~ ~
~~     ~~      ~~        ~~        ~~      ~~        ~~     ~~
                  .-'-.                               .-.
 ~~~  ~~  ~~~   .'  . '.   ~~~  ~~  ~~~  ~~  ~~~  .' . '.  ~~~  ~~
~~~~~~~~~~~~~~'   o   '~~~~~~~~~~~~~~~~~~~~~~~~~'   o   '~~~~~~~~~~~~~~~
 ~  ~~~  ~~      ~  ~~  ~  ~~      ~  ~~~  ~~      ~  ~~  ~  ~~~
""",
    """
~ ~     ~ ~       ~ ~       ~ ~     ~ ~       ~ ~     ~ ~
   ~~     ~~      ~~        ~~        ~~      ~~        ~~     ~~
                  .-'-.                               .-.
  ~~~  ~~  ~~~  .'  . '.  ~~~  ~~  ~~~  ~~  ~~~  .' . '.  ~~  ~~~
~~~~~~~~~~~~~~~'   o   '~~~~~~~~~~~~~~~~~~~~~~~~'   o   '~~~~~~~~~~~~~~~
  ~  ~~~  ~~      ~  ~~  ~  ~~      ~  ~~~  ~~      ~  ~~  ~  ~~~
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


def construire_grille(phase: int) -> list[list[int]]:
    """Construit une image animée de la mer avec vagues et quelques rochers."""
    grille: list[list[int]] = []
    for y in range(HAUTEUR):
        ligne: list[int] = []
        masque_y: str = MASQUE_ROCHERS[y] if y < len(MASQUE_ROCHERS) else ""
        for x in range(LARGEUR):
            c_rocher: str = masque_y[x] if x < len(masque_y) else "."
            if c_rocher != ".":
                ligne.append(int(c_rocher))
            elif y < 7:
                ligne.append(0)
            else:
                # Vagues qui avancent avec `phase`
                onde: int = ((x + phase * 3) + (y * 5)) % 18
                if onde in (0, 1):
                    ligne.append(3)
                elif (y + ((x + phase * 2) // 6)) % 4 == 0:
                    ligne.append(3)
                elif y < 13:
                    ligne.append(1)
                else:
                    ligne.append(2 if onde < 9 else 1)
        grille.append(ligne)
    return grille


def rendre_grille(grille: list[list[int]]) -> list[str]:
    """Convertit la grille de pixels en lignes ANSI avec '▀'."""
    lignes: list[str] = []
    for y in range(0, len(grille) - 1, 2):
        haut: list[int] = grille[y]
        bas: list[int] = grille[y + 1]
        ligne: str = ""
        for x in range(LARGEUR):
            ligne += fg(PALETTE[haut[x]]) + bg(PALETTE[bas[x]]) + "▀"
        lignes.append(ligne + RESET)
    return lignes


def ascii_mer_rochers(tours: int = 24) -> None:
    """Joue l'animation des vagues sur la mer avec quelques rochers."""
    if couleurs_disponibles():
        print()
        nb_lignes: int = HAUTEUR // 2
        for phase in range(tours):
            grille: list[list[int]] = construire_grille(phase)
            lignes: list[str] = rendre_grille(grille)
            if phase > 0:
                print(f"\033[{nb_lignes}A", end="")
            print("\n".join(lignes))
            time.sleep(0.14)
        print()
    else:
        for i in range(tours):
            frame: str = FRAMES_SIMPLE[i % len(FRAMES_SIMPLE)]
            if i > 0:
                print("\033[7A", end="")
            print(frame)
            time.sleep(0.2)


if __name__ == "__main__":
    ascii_mer_rochers()