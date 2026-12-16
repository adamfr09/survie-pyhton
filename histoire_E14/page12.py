from OUTILS.mort import mort
from ASCII.ascii_tempete import ascii_tempete
from OUTILS.statut import statut
from OUTILS.confort_jeu import passer_suite

def page12(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    ascii_tempete()
    print("=== PREMIÈRE NUIT : LA TEMPÊTE ===")
    print("Au milieu de la nuit, une violente tempête s'abat sur l'île.")
    if "abri" in gameState["inventaire"]:
        print("Heureusement, tu as construit un abri. Il te protège de la pluie et du vent, même si la tempête te fatigue.")
        gameState["malade"] = False
        gameState["energie"] -= 10
        res = 15
    else:
        print("Dommage, tu n'as pas construit d'abri. Tu passes la nuit sous la pluie froide et le vent. Au matin, tu es malade et tu as perdu des points de vie.")
        gameState["malade"] = True    #utilisation d'un booléen pour indiquer le statut malade du joueur.
        gameState["vie"] -= 20
        print("Attention, ton niveau de vie peut très vite baisser si tu ne fais pas attention. Tu es en mauvaise posture...")
        print("Vie :", gameState["vie"])
        res = 13

    if mort(gameState):
        res = -1
    else:
        statut(gameState)
    return res
