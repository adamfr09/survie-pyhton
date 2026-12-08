from mort import mort
from OUTILS.minijeu_feu import minijeu_feu
from statut import statut
from ASCII.ascii_feu_camp import ascii_feu_camp

def page8(gameState: dict) -> int:
    res: int = -2

    statut(gameState)
    print("La nuit commence à tomber sur l'île. Tu reviens au campement sur la plage.")

    if "briquet" in gameState["inventaire"]:
        print("Tu as un briquet dans ton inventaire.")
        print("1 - Tenter d'allumer un feu pour te réchauffer et cuire ta nourriture")
        print("2 - Garder tes forces et aller dormir directement")
        choix: str = input("> ")

        if choix == "1":
            if minijeu_feu(gameState):
                gameState["vie"] += 10

                if "stock_poissons" in gameState["inventaire"]:
                    gameState["faim"] += 20
                    print("Tu grilles ton poisson au feu ! Faim +20, Vie +10.")
                else:
                    print("La chaleur du feu te redonne des forces. Vie +10. Malheusereusement, tu n'as pas de nourriture à cuire.")
            else:
                print("Dommage, tu n'as pas réussi à faire prendre le feu.")
            res = 12
        elif choix == "2":
            print("Tu préfères économiser ton briquet pour plus tard.")
            res = 12
        else:
            print("Choix invalide.")
            res = 8
    else:
        print("Dommage, tu n'as pas de briquet : impossible d'allumer un feu ce soir.")
        print("Tu t'installes dans le froid en attendant le matin.")
        res = 12

    mort(gameState)
    return res
