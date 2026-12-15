def page37(gameState: dict) -> int:
    res: int = -2
    print("=== LE SECOURS ===")
    print("Tu attends, le regard tourné vers la mer. Après un long moment, une ombre apparaît au large.")
    print("Un bateau a repéré ton signal et se dirige vers toi. Le personnel te fait monter à bord, te donnent de l'eau et préviennent les secours.")
    print("Tu es enfin hors de danger. Mais que va t 'il t'arriver maintenant ?")
    gameState["moyen_sortie"] = "signal" # on fait ca pour peut etre pouvoir faire un petit recap à la fin.
    res = 40
    return res
