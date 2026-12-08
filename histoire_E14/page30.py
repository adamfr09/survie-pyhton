def page30(gameState: dict) -> int:
    res: int = -2
    print("Tu consolides la structure de ton radeau à l'abri des plus grosses vagues.")
    radeau_solide: bool = "cordes_solides" in gameState["inventaire"] and "assemblage_solide" in gameState["inventaire"]
    if radeau_solide:
        print("Tes cordes solides et tes assemblages bien ajustés maintiennent fermement les troncs ensemble.")
        if "radeau_pret" not in gameState["inventaire"]:
            gameState["inventaire"].append("radeau_pret")
        if "radeau_fragile" in gameState["inventaire"]:
            gameState["inventaire"].remove("radeau_fragile")
    else:
        print("Dommage, il te manque des matériaux fiables. Tu dois utiliser des liens de fortune : le radeau restera fragile.")
        if "radeau_fragile" not in gameState["inventaire"]:
            gameState["inventaire"].append("radeau_fragile")
        if "radeau_pret" in gameState["inventaire"]:
            gameState["inventaire"].remove("radeau_pret")
    if "carte_navigation" in gameState["inventaire"]:
        print("La carte de navigation trouvée dans le coffre t'aide à repérer les courants.")
    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0:
        res = -1
    else:
        res = 32
    return res
