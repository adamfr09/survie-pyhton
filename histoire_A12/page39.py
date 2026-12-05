def page39(gameState: dict) -> int:
    res: int = -2
    print("=== LA TRAVERSÉE ===")
    if "radeau_pret" in gameState["inventaire"] and "assemblage_solide" in gameState["inventaire"]:
        print("Ton radeau est solidement assemblé. Tu attends que les conditions soient favorables, puis tu prends le large.")
        if "carte_navigation" in gameState["inventaire"]:
            print("La carte trouvée dans le coffre t'aide à choisir une direction et à éviter les courants les plus dangereux.")
        print("Après une longue traversée, tu aperçois enfin la côte. Tu atteins le rivage, épuisé mais vivant.")
        gameState["moyen_sortie"] = "radeau"
        res = 40
    else:
        print("Ton embarcation est trop fragile pour résister longtemps aux vagues. Tu dois regagner la plage avant qu'elle ne se disloque.")
        print("Tu as échoué à quitter l'île cette fois-ci, mais tu peux encore tenter de rejoindre un point élevé pour attirer l'attention.")
        res = 38
    return res
