def page23(gameState: dict) -> int:
    res: int = -2
    print("=== DEUXIÈME NUIT ===")
    print("La nuit tombe sur l'île. Tu essaies de reprendre des forces avant le lendemain.")
    gameState["energie"] -= 10

    if gameState.get("malade", False):
        if "kit_soin" in gameState["inventaire"]:
            print("La fièvre t'empêche de dormir. Tu ouvres le nécessaire de premiers secours et utilises le matériel adapté pour soigner tes blessures et limiter l'infection.")
            gameState["inventaire"].remove("kit_soin")
            gameState["malade"] = False
            gameState["vie"] += 20
            print("Grâce au kit, ton état s'améliore nettement. Tu peux enfin te reposer.")
        else:
            print("Sans traitement, la maladie t'affaiblit pendant la nuit.")
            gameState["vie"] -= 20

    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["vie"] <= 0 or gameState["energie"] <= 0:
        res = -1
    else:
        gameState["jour"] = 3
        res = 24

    return res
