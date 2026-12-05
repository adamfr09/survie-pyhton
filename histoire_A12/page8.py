from OUTILS.minijeu_feu import minijeu_feu
from statut import statut


def page8(gameState: dict) -> int:
    res: int = -2
    statut(gameState)
    print("La nuit commence à tomber. Tu regagnes ton campement sur la plage.")

    if "briquet" in gameState["inventaire"]:
        print("Tu as encore le briquet trouvé après le naufrage.")
        print("1 - Essayer d'allumer un feu  2 - Économiser tes forces et dormir")
        choix: str = input("> ")
        if choix == "1":
            if minijeu_feu(gameState):
                gameState["vie"] += 10
                if "stock_poissons" in gameState["inventaire"]:
                    gameState["energie"] += 20
                    gameState["inventaire"].remove("stock_poissons")
                    print("Tu fais cuire les poissons que tu avais gardés. Ce repas te redonne de l'énergie et la chaleur du feu te réconforte.")
                else:
                    print("Le feu te réchauffe. Tu récupères un peu de forces, même si tu n'as rien à faire cuire.")
            else:
                print("Tu n'as pas réussi à allumer le feu. Tu devras passer la nuit sans cette source de chaleur.")
            res = 12
        elif choix == "2":
            print("Tu préfères économiser ton briquet et te reposer.")
            res = 12
        else:
            print("Choix invalide. Saisis 1 ou 2.")
            res = 8
    else:
        print("Tu n'as pas de briquet. Impossible d'allumer un feu ce soir ; tu t'installes pour la nuit en attendant le matin.")
        res = 12

    return res
