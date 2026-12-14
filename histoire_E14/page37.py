def page37(gameState: dict) -> int:
    res: int = -2
    print("=== LE SECOURS ===")
    print("Tu attends, le regard tourné vers la mer. Après un long moment, une ombre apparaît au large.")
    print("Un bateau a repéré ton signal et se dirige vers toi. Le personnel te fait monter à bord, te donnent de l'eau et préviennent les secours.")
    print("Tu es enfin hors de danger. Mais avant de rentrer chez toi, il te reste à raconter ce que tu as vécu.")
    gameState["moyen_sortie"] = "signal" # on fait ca pour pouvoir faire un petit recap à la fin.
    res = 40
    return res
