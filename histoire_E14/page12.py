from mort import mort
from ASCII.ascii_tempete import ascii_tempete
from statut import statut


def page12(gameState: dict) -> int:
    res: int = -2

    ascii_tempete()
    print("=== NUIT 1 : LA TEMPÊTE ===")
    print("En pleine nuit, un cyclone s'abat violemment sur l'île !")

    if "abri" in gameState["inventaire"]:
        print("Heureusement, tu avais construit une cabane !")
        print("Les planches craquent sous les rafales mais ton abri te protège de la pluie glacée.")
        gameState["malade"] = False
        gameState["faim"] -= 10
        statut(gameState)
        res = 15
    else:
        print("Dommage, tu n'as pas construit de cabane !")
        print("Tu passes toute la nuit sous des trombes d'eau glacée et un vent glacial.")
        gameState["malade"] = True
        gameState["vie"] -= 20
        statut(gameState)
        if gameState["vie"] <= 0:
            res = -1
        else:
            res = 13

    mort(gameState)
    return res