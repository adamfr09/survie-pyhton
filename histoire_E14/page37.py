def page37(gameState: dict) -> int:
    res: int = -2
    print("=== LE SECOURS ===")
    print("Tu attends, le regard fixé sur l'horizon. Après un long moment, une silhouette apparaît au large.")
    print("Le bateau a repéré ton signal et se dirige vers l'île. Les marins te hissent à bord, te donnent de l'eau et préviennent les secours.")
    print("Tu es enfin hors de danger. Mais avant de rentrer chez toi, il te reste à raconter ce que tu as vécu.")
    gameState["moyen_sortie"] = "signal"
    res = 40
    return res
