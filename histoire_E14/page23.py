def page23(gameState: dict) -> int:
    res: int = -2
    print("=== DEUXIÈME NUIT ===")
    print("La nuit tombe sur l'île. Tu essaies de reprendre des forces avant le lendemain.")
    gameState["energie"] -= 10

    # On utilise le kit de soin. Il soigne de la maladie de la tempete et de la plante si elle était toxique.


    if gameState.get("malade", False): # Vérifie si le joueur est malade pour rentrer dans le if. Si "malade" n'est pas encore dans le dictionnaire, .get renvoie False par défaut.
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
    elif gameState.get("malade", False):  # retour en arriere car il n'y avait plus rien sur la page 14 apres certaines modifs. la page 14 repensente la mort a cuase de la tempete.
        res = 14
    else:
        res = 24
    return res
