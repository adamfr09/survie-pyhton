def page10(gameState: dict) -> int:
    res: int = -2

    print("En longeant la plage jusqu'à une crique rocheuse, tu observes le mouvement des marées.")
    print("Tu ramasses quelques coquillages comestibles et notes l'heure de la marée basse.")
    gameState["faim"] += 10
    if "indice_maree" not in gameState["inventaire"]:
        gameState["inventaire"].append("indice_maree")
    print("La nuit approche : tu retournes au campement.")
    res = 8

    return res