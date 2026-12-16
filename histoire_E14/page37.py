from OUTILS.confort_jeu import passer_suite

def page37(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("=== LE SECOURS ===")
    print("Tu attends, le regard tourné vers la mer. Après un long moment, une ombre apparaît au large.")
    print("Un bateau a repéré ton signal et se dirige vers toi. Les membres de l'équipage te font monter à bord, te donnent de l'eau et préviennent les secours.")
    print("Tu es enfin hors de danger. Mais que va t'il t'arriver maintenant ?")
    gameState["moyen_sortie"] = "signal" # on fait ça pour peut-être pouvoir faire un petit recap à la fin.
    res = 40
    return res
