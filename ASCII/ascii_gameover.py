"""
ascii_gameover : écran GAME OVER animé sur l'île : "PERDU" au-dessus,
une personne d'abord debout sur la plage au bord de l'eau, puis allongée.
"""

import os
import sys
import time

# Palette : (0) nuit/ciel, (1) eau foncée, (2) vagues/écume, (3) sable, (4) silhouette/t-shirt, (5) peau
PALETTE_PLAGE = [
    (13, 18, 42),
    (20, 75, 125),
    (95, 195, 220),
    (210, 175, 115),
    (55, 65, 95),
    (225, 175, 145),
]

# Police 5 x 7 pour écrire PERDU au-dessus de la scène
POLICE_PERDU: dict = {
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
}

COULEUR_PERDU = (230, 35, 105)

# Base 64 x 16 : mer en haut, écume ligne 4, sable en bas
BASE_PLAGE: list = [
    "0000000000000000000000000000000000000000000000000000000000000000",
    "1111111111111111111111111111111111111111111111111111111111111111",
    "1122111111111122211111111111111122111111111112221111111111111122",
    "1111111111111111111111111111111111111111111111111111111111111111",
    "2222222222222222222222222222222222222222222222222222222222222222",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
    "3333333333333333333333333333333333333333333333333333333333333333",
]

# Étapes de chute de la personne : debout -> penche -> s'affaisse -> presque à plat -> allongée
FRAMES_CHUTE: list = [
    {
        6: (31, 32, "55"),
        7: (31, 32, "55"),
        8: (30, 33, "4444"),
        9: (30, 33, "4444"),
        10: (30, 33, "4444"),
        11: (30, 33, "4444"),
        12: (30, 33, "4444"),
        13: (30, 33, "4444"),
    },
    {
        7: (32, 34, "555"),
        8: (31, 34, "4444"),
        9: (31, 34, "4444"),
        10: (30, 34, "44444"),
        11: (30, 33, "4444"),
        12: (30, 33, "4444"),
        13: (30, 33, "4444"),
    },
    {
        9: (32, 35, "5444"),
        10: (31, 35, "44444"),
        11: (30, 34, "44444"),
        12: (30, 33, "4444"),
        13: (30, 33, "4444"),
    },
    {
        11: (28, 36, "554444444"),
        12: (28, 35, "44444444"),
        13: (29, 34, "444444"),
    },
    {
        12: (25, 38, "55444444444444"),
        13: (25, 38, "55444444444444"),
    },
]

FRAMES_SIMPLE: list = [
    """
                              PERDU
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~  ~~~~~~~~~~  ~~~~~~~~~~~~~~~~~~  ~~~~~~~~~~  ~~~~~~~~
................................................................
                              (o)
                               |
                              /|\\
                               |
                              / \\
                         (debout...)
""",
    """
                              PERDU
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~  ~~~~~~~~~~  ~~~~~~~~~~~~~~~~~~  ~~~~~~~~~~  ~~~~~~~~
................................................................
                                \\(o)
                                 |\\
                                 | \\
                         (il chancelle...)
""",
    """
                              PERDU
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~  ~~~~~~~~~~  ~~~~~~~~~~~~~~~~~~  ~~~~~~~~~~  ~~~~~~~~
................................................................


                        ___(o)___
                        (il s'effondre...)
""",
    """
                              PERDU
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~  ~~~~~~~~~~  ~~~~~~~~~~~~~~~~~~  ~~~~~~~~~~  ~~~~~~~~
................................................................



                     (o)================o
                           GAME OVER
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


def fg(c: tuple) -> str:
    """Code ANSI pour la couleur du texte."""
    res: str = f"\033[38;2;{c[0]};{c[1]};{c[2]}m"
    return res


def bg(c: tuple) -> str:
    """Code ANSI pour la couleur du fond."""
    res: str = f"\033[48;2;{c[0]};{c[1]};{c[2]}m"
    return res


RESET = "\033[0m"


def construire_banniere_perdu(largeur: int) -> list:
    """Construit la bannière 'PERDU' centrée au-dessus de la scène."""
    lignes: list = []
    mot: str = "PERDU"
    for rang in range(7):
        motif: str = ""
        for i in range(len(mot)):
            if i > 0:
                motif += "."
            motif += POLICE_PERDU[mot[i]][rang]
        marge: int = (largeur - len(motif)) // 2
        ligne: str = ""
        for x in range(largeur):
            idx_lettre: int = x - marge
            if 0 <= idx_lettre < len(motif) and motif[idx_lettre] == "#":
                ligne += bg(PALETTE_PLAGE[0]) + fg(COULEUR_PERDU) + "#" + RESET
            else:
                ligne += bg(PALETTE_PLAGE[0]) + " " + RESET
        lignes.append(ligne)
    return lignes


def construire_grille(frame: dict) -> list:
    """Applique la position de la personne sur la grille de la plage."""
    grille: list = []
    for y in range(len(BASE_PLAGE)):
        ligne_chars: list = list(BASE_PLAGE[y])
        if y in frame:
            x_debut, _x_fin, motif = frame[y]
            for i in range(len(motif)):
                x: int = x_debut + i
                if 0 <= x < len(ligne_chars):
                    ligne_chars[x] = motif[i]
        grille.append("".join(ligne_chars))
    return grille


def rendre_grille(grille: list) -> list:
    """Convertit la grille en lignes colorées avec demi-blocs '▀'."""
    lignes: list = []
    largeur: int = len(grille[0])
    for y in range(0, len(grille) - 1, 2):
        haut: str = grille[y]
        bas: str = grille[y + 1]
        ligne: str = ""
        for x in range(largeur):
            c_haut = PALETTE_PLAGE[int(haut[x])]
            c_bas = PALETTE_PLAGE[int(bas[x])]
            ligne += fg(c_haut) + bg(c_bas) + "▀"
        lignes.append(ligne + RESET)
    return lignes


def ascii_gameover() -> None:
    """Affiche 'PERDU' au-dessus et anime la chute sur la plage."""
    if couleurs_disponibles():
        print()
        largeur: int = len(BASE_PLAGE[0])
        banniere: list = construire_banniere_perdu(largeur)
        for ligne_banniere in banniere:
            print(ligne_banniere)
        nb_lignes_scene: int = len(BASE_PLAGE) // 2
        for index in range(len(FRAMES_CHUTE)):
            grille: list = construire_grille(FRAMES_CHUTE[index])
            lignes_scene: list = rendre_grille(grille)
            if index > 0:
                print(f"\033[{nb_lignes_scene}A", end="")
            print("\n".join(lignes_scene))
            time.sleep(0.35 if index < len(FRAMES_CHUTE) - 1 else 0.1)
        print()
    else:
        for i in range(len(FRAMES_SIMPLE)):
            if i > 0:
                print("\033[11A", end="")
            print(FRAMES_SIMPLE[i])
            time.sleep(0.4)


def page_gameover(gameState: dict) -> int:
    """Page game over : 'PERDU' au-dessus, puis la personne tombe allongée."""
    res: int = -1

    ascii_gameover()
    print("=== GAME OVER ===")
    print("Tu restes d'abord debout face aux vagues, puis tes jambes lâchent.")
    print("Tu tombes allongé sur le sable au bord de l'eau.")
    print(f"Jour atteint : {gameState.get('jour', 1)}")

    return res


if __name__ == "__main__":
    page_gameover({"jour": 3})