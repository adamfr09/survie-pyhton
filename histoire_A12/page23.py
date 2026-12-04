def page23(gameState: dict) -> int:
    res: int = -2
    print("=== DEUXIÈME NUIT ===")
    print("La nuit tombe sur l'île. Tu essaies de reprendre des forces avant le lendemain.")
    gameState["faim"] -= 10

    if gameState.get("malade", False):
        if "kit_soin" in gameState["inventaire"]:
            print("Tu utilises le nécessaire de premiers secours trouvé dans le coffre. Il t'aide à reprendre des forces.")
            gameState["inventaire"].remove("kit_soin")
            gameState["malade"] = False
            gameState["vie"] += 10
        else:
            print("La maladie non soignée t'affaiblit pendant la nuit.")
            gameState["vie"] -= 20

    print(f"Vie : {gameState['vie']} | Faim : {gameState['faim']}")
    if gameState["vie"] <= 0 or gameState["faim"] <= 0:
        res = -1
    else:
        gameState["jour"] = 3
        res = 24

    return res
