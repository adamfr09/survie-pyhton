from mort import mort

def page30(gameState: dict) -> int:
    res: int = -2

    print("Tu consolides la structure de ton radeau à l'abri des plus grosses vagues.")

    if "cordes_solides" in gameState["inventaire"]:
        print("Tes cordes solides maintiennent fermement les troncs ensemble.")
    else:
        print("Dommage, tu n'as pas de cordes solides : tu dois faire avec des liens de fortune.")

    if "carte_navigation" in gameState["inventaire"]:
        print("La carte de navigation trouvée dans le coffre t'aide à repérer les courants.")

    if "radeau_pret" not in gameState["inventaire"]:
        gameState["inventaire"].append("radeau_pret")

    gameState["faim"] -= 10
    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
    if gameState["faim"] <= 0:
        res = -1
    else:
        res = 32

    mort(gameState)
    return res
