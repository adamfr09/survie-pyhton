from ASCII.ascii_plante import ascii_plante
from OUTILS.minijeux import enigme_plante


def page16(gameState: dict) -> int:
    res: int = -2

    ascii_plante()
    print("Sous les grands arbres, tu repères une plante aux fleurs violettes.")
    print("Tu ne sais pas si elle est comestible ou mortellement toxique.")
    print("1 - L'observer attentivement avant de décider")
    print("2 - La manger tout de suite sans attendre")
    choix: str = input("> ")

    if choix == "1":
        if enigme_plante(gameState):
            print("Ton analyse est juste : tu reconnais une plante médicinale !")
            if "plante_sûre" not in gameState["inventaire"]:
                gameState["inventaire"].append("plante_sûre")
        else:
            print("Tu n'es pas sûr de ton analyse... le doute persiste.")
        res = 19
    elif choix == "2":
        res = 20
    else:
        print("Choix invalide.")
        res = 16

    return res