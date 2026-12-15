from ASCII.ascii_epave import ascii_epave
from ASCII.ascii_plage_choix import ascii_plage_choix

def page1(gameState: dict) -> int:
    res: int = -2
    ascii_epave()
    ascii_plage_choix()
    print("             ")
    print(f"{gameState['nom']}, tu te retrouves au milieu de la plage, entouré de débris. Le naufrage vient de se produire. Tu dois agir rapidement pour préparer ta survie.")
    print("1 - Fouiller les bagages  2 - Fouiller les affaires des victimes")
    
    # Nous avons utiliser un while car on avait pas d'autre endroit où en utiliser à ce moment, afin de respecter les consignes. On l'a donc utilisé pour la majorité de nos pages car ca marchait bien.
    # Le jeu reprosose le choix jusqu'à ce que le joueur choisisse un chemin existant.
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()     #.strip() permet de supprimer les espaces avant ou après la saisie du choix pour éviterles erreurs de saisie.
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")
    if choix == "1":   
        gameState["inventaire"].extend(["fusée de détresse", "boîte de conserve", "chaussures"])
        print("Tu récupères des provisions, des chaussures et une fusée de détresse. Tu disposes d'un moyen de signaler ta présence.")
    else:
        gameState["inventaire"].extend(["couteau", "clé secrète", "briquet"])
        print("Tu récupères un couteau, un briquet dont tu ignores s'il fonctionne encore et une mystérieuse clé.")
    res = 2
    return res
