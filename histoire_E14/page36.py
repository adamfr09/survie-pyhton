from ASCII.ascii_fusée_detresse import ascii_fusee_detresse
from ASCII.ascii_feu_camp_fumee import ascii_feu_camp_fumee
from OUTILS.confort_jeu import passer_suite
def page36(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    
    print("Tu déclenches ton signal en direction du large et tu regardes l'horizon.")
    if "fusée de détresse" in gameState["inventaire"]:
        gameState["inventaire"].remove("fusée de détresse")

        print("La fusée s'élève dans le ciel et illumine brièvement l'horizon. Tu as utilisé ton unique fusée ; il ne te reste qu'à espérer.")
        ascii_fusee_detresse()
        res = 37
    elif "briquet" in gameState["inventaire"] and "signal_pret" in gameState["inventaire"]:
        print("Le feu que tu as préparé produit une colonne de fumée visible depuis le large. Tu dois maintenant attendre qu'un bateau la remarque.")
        ascii_feu_camp_fumee()
        res = 37
    else:
        print("Dommage, ton matériel ne permet pas de produire un signal assez visible. Personne ne semble te repérer.")
        res = 38
    return res
