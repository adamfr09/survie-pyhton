def page30(gameState: dict) -> int:
    res: int = -2
    inventaire = gameState["inventaire"]
    print("À l'abri des vagues, tu termines ton radeau avec les cordes solides et le couteau.")
    if "radeau_solide" not in inventaire:
        inventaire.append("radeau_solide")
    if "radeau_fragile" in inventaire:
        inventaire.remove("radeau_fragile")

    if "carte_navigation" in inventaire:
        print("La carte de navigation trouvée dans le coffre t'aide à repérer les courants, et te sera surement très utile si tu tente une trversée")

    gameState["energie"] -= 10
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0:
        res = -1
    else:
        res = 32
    return res
