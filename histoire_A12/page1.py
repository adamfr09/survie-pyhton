from ASCII.ascii_epave import ascii_epave
from ASCII.ascii_plage_choix import ascii_plage_choix


def page1(gameState: dict) -> int:
    res: int = -2
    ascii_epave()
    ascii_plage_choix()
    print(f"{gameState['nom']}, tu te retrouves au milieu de la plage, entouré de débris. Le naufrage vient de se produire. Tu dois agir rapidement pour préparer ta survie.")
    print("1 - Fouiller les bagages  2 - Fouiller les affaires des victimes")
    choix: str = input("> ")

    if choix == "1":
        gameState["inventaire"].extend(["fusée de détresse", "boîtes de conserve", "chaussures"])
        print("Tu fouilles plusieurs sacs. Tu récupères des boîtes de conserve, une paire de chaussures et une fusée de détresse. Ces objets pourraient t'être utiles.")
        res = 2
    elif choix == "2":
        gameState["inventaire"].extend(["couteau", "clé secrète", "briquet"])
        print("Tu récupères un couteau, un briquet dont tu ignores s'il fonctionne encore et une mystérieuse clé trouvée dans une poche. Tu les ranges soigneusement.")
        res = 2
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 1

    return res
