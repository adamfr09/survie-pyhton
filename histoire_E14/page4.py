from ASCII.ascii_abri_planches import ascii_abri_planches

def page4(gameState: dict) -> int:
    res: int = -2
    print("            ")
    ascii_abri_planches()
    print("Ton abri est terminé. La construction t'a demandé beaucoup d'énergie. Préfères-tu te reposer ou partir explorer l'île ?")
    print("1 - Se reposer  2 - Explorer l'île")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        gameState["energie"] -= 5
        gameState["vie"] += 20
        print("Tu te reposes à l'abri et récupères des forces.") 
        print(f"Énergie : {gameState['energie']} | Vie : {gameState['vie']}")
        res = 8
    elif choix == "2":
        print("Tu quittes le campement pour aller explorer l'île. Tu devras retrouver ton chemin avant la nuit.")
        res = 7
    else:
        print("Choix invalide. Saisis 1 ou 2.")
        res = 4
    return res
