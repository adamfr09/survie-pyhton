from OUTILS.confort_jeu import passer_suite

def page45(gameState: dict) -> int:
    res: int = -2
    if "master_imami" in gameState["inventaire"]:
        print("Tu racontes ton histoire, et tu leur expliques comment tu as appris à coder grâce à l'IMAMI.")
        print("Ton niveau est fabuleux et tu deviens le MBAPPE de l'informatique.")
        res = 46
    else: 
        print ("Ils voient que tu es une fraude et ne veulent plus entendre parler de toi")
        res =47
        passer_suite()
    return res    

