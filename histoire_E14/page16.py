from mort import mort
from ASCII.ascii_plante import ascii_plante
from OUTILS.enigme_plante import enigme_plante


def page16(gameState: dict) -> int:
    res: int = -2

    ascii_plante()
    print("Sous les grands arbres, tu repères une plante aux fleurs violettes.")
    print("Tu ne sais pas si elle est comestible ou mortellement toxique.")
    if enigme_plante(gameState):
        print("Ton analyse est juste : tu reconnais une plante médicinale !")
        if "plante_sûre" not in gameState["inventaire"]:
            gameState["inventaire"].append("plante_sûre")
    else:
        print("Tu n'es pas sûr de ton analyse... le doute persiste.")
    res = 19
    mort(gameState)
    return res
