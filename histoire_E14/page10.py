from mort import mort
from ASCII.ascii_ile_pointe import ascii_ile_pointe

def page10(gameState: dict) -> int:
    res: int = -2
    print("En longeant la plage, tu atteins une petite crique rocheuse.")
    ascii_ile_pointe()
    print("Tu observes les marées et repères des coquillages sur les rochers. Tu notes l'heure à laquelle la mer se retire.")
    if "indice_maree" not in gameState["inventaire"]:
        gameState["inventaire"].append("indice_maree")
    print("La nuit approche. Tu retournes au campement avec une information qui pourrait t'être utile.")
    res = 8
    return res
