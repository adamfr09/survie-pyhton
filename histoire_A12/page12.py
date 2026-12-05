from ASCII.ascii_tempete import ascii_tempete
from statut import statut


def page12(gameState: dict) -> int:
    res: int = -2
    ascii_tempete()
    print("=== PREMIÈRE NUIT : LA TEMPÊTE ===")
    print("Au milieu de la nuit, une violente tempête s'abat sur l'île.")

    if "abri" in gameState["inventaire"]:
        print("Heureusement, tu as construit un abri. Les planches tremblent sous les rafales, mais elles te protègent de la pluie et du vent.")
        gameState["malade"] = False
        gameState["energie"] -= 10
        statut(gameState)
        res = 15
    else:
        print("Tu n'as pas construit d'abri. Tu passes la nuit sous la pluie glacée, exposé au vent.")
        gameState["malade"] = True
        gameState["vie"] -= 20
        statut(gameState)
        res = -1 if gameState["vie"] <= 0 else 13

    return res
