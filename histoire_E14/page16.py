from mort import mort
from ASCII.ascii_plante import ascii_plante
from OUTILS.enigme_plante import enigme_plante


def page16(gameState: dict) -> int:
    res: int = -2
    ascii_plante()
    print("Sous les grands arbres, tu remarques une plante aux fleurs violettes.")
    print("Tu ne connais pas cette espèce et tu ignores si elle peut être dangereuse.")
    print("Tu prends le temps de l'observer, sans la toucher ni la goûter.")
    if enigme_plante(gameState):
        print("Tu penses avoir reconnu une plante médicinale. Tu gardes cette hypothèse en tête.")
        if "plante_sûre" not in gameState["inventaire"]:
            gameState["inventaire"].append("plante_sûre")
    else:
        print("Tu préfères ne pas prendre de risque. Tu n'es pas certain de l'identification.")
    res = 19
<<<<<<< HEAD:histoire_A12/page16.py
=======
    mort(gameState)
>>>>>>> origin/main:histoire_E14/page16.py
    return res
