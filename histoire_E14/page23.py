from mort import mort

def page23(gameState: dict) -> int:
    res: int = -2
    print("=== DEUXIÈME NUIT ===")
    print("La nuit tombe sur l'île. Tu essaies de reprendre des forces avant le lendemain.")
    gameState["energie"] -= 10

    if gameState.get("malade", False):
        if "kit_soin" in gameState["inventaire"]:
            print("Heureusement, tu as trouvé le kit de soin dans le coffre. Tu l'utilises pour te soigner avant que la nuit ne passe.")
            gameState["inventaire"].remove("kit_soin")
            gameState["malade"] = False
            gameState["vie"] += 20
            print("Le traitement fonctionne : ta fièvre diminue et tu récupères des forces.")
        else:
            print("Dommage, tu n'as pas trouvé le kit de soin qui se trouvait sur l'île. Sans traitement, la maladie t'affaiblit pendant la nuit.")
            gameState["vie"] -= 20

    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["vie"] <= 0 or gameState["energie"] <= 0:
        res = -1
    else:
        gameState["jour"] = 3
        res = 24
<<<<<<< HEAD:histoire_A12/page23.py
=======

    mort(gameState)
>>>>>>> origin/main:histoire_E14/page23.py
    return res
