from OUTILS.mort import mort
from ASCII.ascii_kit_soin import ascii_kit_soin
from OUTILS.confort_jeu import passer_suite

def page23(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    print("=== DEUXIÈME NUIT ===")
    print("La nuit tombe sur l'île. Tu essaies de reprendre des forces avant le lendemain.")
    gameState["energie"] -= 10

    # On utilise le kit de soin. Il soigne de la maladie de la tempete et de la plante si elle était toxique.

    if gameState["malade"]: # Vérifie si le joueur est malade pour rentrer dans le if. Si "malade" n'est pas encore dans le dictionnaire, .get renvoie False par défaut.
        passer_suite()
        if "kit_soin" in gameState["inventaire"]:
            print("La maladie t'empêche de dormir. Heureusement, tu as trouvé le kit de soin dans le coffre. Tu l'utilises avant que la nuit ne passe.")
            gameState["inventaire"].remove("kit_soin")
            gameState["malade"] = False
            gameState["vie"] += 20
            ascii_kit_soin()
            print("Le traitement fonctionne : ta fièvre diminue et tu récupères des forces.")
        else:
            print("Dommage, tu n'as pas trouvé le kit de soin qui se trouvait sur l'île.")
            print("Sans traitement, ton état s'aggrave pendant la nuit.")
            gameState["vie"] -= 20

    if gameState["malade"]:   # retour en arrière car il n'y avait plus rien sur la page 14 après certaines modifs.
        res = 14
    elif mort(gameState):  
        res = -1
    else:
        res = 24
    return res
