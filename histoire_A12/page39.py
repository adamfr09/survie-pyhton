def page39(gameState: dict) -> int:
    res: int = -2
    print("=== FIN : LA TRAVERSÉE ===")
    if "radeau_pret" in gameState["inventaire"] and "assemblage_solide" in gameState["inventaire"]:
        print("Ton radeau est solidement assemblé. Tu attends que les conditions soient favorables, puis tu prends le large.")
        if "carte_navigation" in gameState["inventaire"]:
            print("La carte trouvée dans le coffre t'aide à choisir une direction et à éviter les courants les plus dangereux.")
        print("Après une longue traversée, tu aperçois enfin la côte. Tu as réussi à quitter l'île.")
        res = 0
    else:
        print("Ton embarcation est trop fragile pour résister longtemps aux vagues. La traversée tourne court et tu dois renoncer.")
        print("Épuisé, tu ne peux plus poursuivre ton aventure.")
        res = -1
    return res
