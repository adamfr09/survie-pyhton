from OUTILS.minijeu_feu import minijeu_feu
from OUTILS.statut import statut
from ASCII.ascii_feu_camp import ascii_feu_camp
from OUTILS.confort_jeu import passer_suite

def page8(gameState: dict) -> int:
    res: int = -2
    statut(gameState)      #comme c'est la fin de la journée on rappelle les stats du joueur et ce qu'il possède.
    passer_suite()
    print("La nuit commence à tomber. Tu regagnes ton campement sur la plage.")

    if "briquet" in gameState["inventaire"]:   # Le briquet conditionne l'accès au mini-jeu.
        print("Tu as encore le briquet trouvé après le naufrage.")
        choix: str = ""
        while choix not in ("1", "2"):
            print("1 - Essayer d'allumer un feu  2 - Économiser tes forces et dormir")
            choix = input("> ").strip()
            if choix not in ("1", "2"):
                print("Choix invalide. Saisis 1 ou 2.")

        if choix == "1":
            if minijeu_feu(gameState):
                ascii_feu_camp()
                gameState["vie"] += 10
                print("Tu réussis à allumer un feu : sa chaleur te redonne un peu de vie.")
                passer_suite()
                if "stock_poissons" in gameState["inventaire"]:
                    gameState["energie"] += 30
                    gameState["inventaire"].remove("stock_poissons")
                    print("Tu fais cuire les poissons pêchés tout à l'heure. Ce repas te redonne de l'énergie.")
                else:
                    print("Tu n'as pas de réserve de poissons : tu profites de la chaleur, mais tu ne récupères pas d'énergie grâce à un repas.")
            else:
                print("Tu n'arrives pas à allumer le feu. Tu passes la nuit sans sa chaleur et sans pouvoir faire cuire tes réserves.")
        else:
            print("Tu renonces à allumer le feu. Tu économises ton briquet, mais tu ne profites ni de sa chaleur ni d'un repas chaud.")
        res = 12
    else:
        print("Dommage, tu n'as pas de briquet. Tu ne peux pas allumer de feu ce soir.")
        if "boîte de conserve" in gameState["inventaire"]:
            print("Cependant, tu as récupéré une boîte de conserve dans les bagages. Veux-tu la manger froide pour récupérer de l'énergie ?")
            choix: str = ""
            while choix not in ("1", "2"):
                print("1 - Oui  2 - Non")
                choix = input("> ").strip()
                if choix not in ("1", "2"):
                    print("Choix invalide. Saisis 1 ou 2.")
            if choix == "1":
                gameState["energie"] +=20
                gameState["inventaire"].remove("boîte de conserve")
                print("Tu n'as pas de feu pour la réchauffer mais tu ouvres la boîte de conserve. Ce repas te redonne de l'énergie.") 
        res = 12 

    statut(gameState)
    return res
