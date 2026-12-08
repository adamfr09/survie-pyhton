def page23(gameState: dict) -> int:
    res: int = -2
    print("=== DEUXIÈME NUIT ===")
    print("La nuit tombe sur l'île. Tu essaies de reprendre des forces avant le lendemain.")
    gameState["energie"] -= 10

    # # Le kit soigne la maladie ; sans lui, l'état du joueur continue de s'aggraver.
    if gameState.get("malade", False):
        if "kit_soin" in gameState["inventaire"]:
            print("Heureusement, tu as trouvé le kit de soin dans le coffre. Tu l'utilises avant que la nuit ne passe.")
            gameState["inventaire"].remove("kit_soin")
            gameState["malade"] = False
            gameState["vie"] += 20
            print("Le traitement fonctionne : ta fièvre diminue et tu récupères des forces.")
        else:
            print("Dommage, tu n'as pas trouvé le kit de soin qui se trouvait sur l'île.")
            print("Sans traitement, ton état s'aggrave pendant la nuit.")
            gameState["vie"] -= 20

    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["vie"] <= 0 or gameState["energie"] <= 0:
        res = -1
    elif gameState.get("malade", False):
        # # La page 14 représente la conséquence de la tempête sans abri ni remède.
        res = 14
    else:
        gameState["jour"] = 3
        res = 24
    return res
