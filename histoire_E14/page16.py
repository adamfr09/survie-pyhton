from ASCII.ascii_plante import ascii_plante
from OUTILS.enigme_plante import enigme_plante
from OUTILS.confort_jeu import passer_suite

def page16(gameState: dict) -> int:
    res: int = -2
    passer_suite()

    ascii_plante()
    print("Sous les arbres, tu vois des fleurs violettes.")
    print("Tu ne connais pas cette espèce et tu ignores si elle peut être dangereuse.")
    if enigme_plante(gameState):
        print("Tu penses avoir reconnu une plante médicinale. Tu prends la plante avec toi.")
        gameState["inventaire"].append("plante_sûre")
    else:
        print("Tu préfères ne pas prendre de risque. Tu n'es pas certain de l'identification.")
    res = 19
    return res
