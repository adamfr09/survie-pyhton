from ASCII.ascii_traversee import ascii_traversee


def page39(gameState: dict) -> int:
    res: int = -2
    print("=== LA TRAVERSÉE ===")
    if "radeau_pret" in gameState["inventaire"] and "assemblage_solide" in gameState["inventaire"] and "cordes_solides" in gameState["inventaire"]:
        print("Ton radeau est solidement assemblé. Tu attends que les conditions soient favorables, puis tu prends le large.")
        ascii_traversee()
        if "carte_navigation" in gameState["inventaire"]:
            print("La carte trouvée dans le coffre t'aide à choisir une direction et à éviter les courants les plus dangereux.")
        print("Après une longue traversée, tu aperçois enfin la côte. Tu atteins le rivage, épuisé mais vivant.")
        gameState["moyen_sortie"] = "radeau"
        res = 40
    else:
        print("Dommage, ton embarcation est trop fragile : les vagues la repoussent vers la plage.")
        print("Tu échoues dans ta tentative de traversée. Tu peux encore essayer d'envoyer un signal de détresse.")
        # # Le radeau fragile est consommé : le joueur ne peut pas répéter une tentative identique.
        if "radeau_fragile" in gameState["inventaire"]:
            gameState["inventaire"].remove("radeau_fragile")
        res = 35
    return res
