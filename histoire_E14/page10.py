from OUTILS.mort import mort
from ASCII.ascii_mer_rochers import ascii_mer_rochers
def page10(gameState: dict) -> int:
    res: int = -2
    print("         ")
    print("En longeant la plage, tu atteins une petite crique rocheuse.")
    print("Tu observes les marées et notes l'heure à laquelle la mer se retire.")
    ascii_mer_rochers()
    if "indice_maree" not in gameState["inventaire"]:
        gameState["inventaire"].append("indice_maree")
    print("La nuit approche. Tu retournes au campement avec une information qui pourrait t'être utile.")
    res = 8

    if mort(gameState):
        res = -1
    return res
