from ASCII.ascii_radeau_fragile import ascii_radeau_fragile
from OUTILS.confort_jeu import passer_suite

def page31(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    
    print("Avec un seul des deux outils, tu termines un radeau de fortune aux attaches fragiles.")
    print(f"Vie : {gameState['vie']} | Énergie : {gameState['energie']}")
    if gameState["energie"] <= 0:
        print("Tes efforts t'épuisent. Tu ne peux pas continuer.")
        res = -1
    else:
       gameState["inventaire"].append("radeau_fragile")
       print("Il pourra peut-être flotter, mais une traversée sera risquée. Réfléchis bien avant de te lancer")
       ascii_radeau_fragile()
       res = 32
    return res
