from mort import mort
from ASCII.ascii_peche_plage import ascii_peche_plage

def page3(gameState: dict) -> int:
    res: int = -2
    print("          ")
    ascii_peche_plage()
    print("Il te reste du temps pendant cet après-midi. Préfères-tu pêcher pour constituer quelques réserves ou te reposer afin de reprendre des forces ?")
    print("1 - Pêcher  2 - Se reposer")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":
        gameState["energie"] += 10
        if "stock_poissons" not in gameState["inventaire"]:
            gameState["inventaire"].append("stock_poissons")
        print("Tu attrapes plusieurs poissons et en gardes pour plus tard. Tu récupères de l'énergie et auras un repas pour la nuit si tu allume un feu.")
        res = 5
    else:
        gameState["energie"] -= 5
        gameState["vie"] += 20
        print("Tu te reposes et récupères de la vie, mais tu ne constitues aucune réserve de nourriture. Fait attention")
        res = 8
    print(f"Vie : {gameState['vie']}")
    print(f"Énergie : {gameState['energie']}")
    return res
