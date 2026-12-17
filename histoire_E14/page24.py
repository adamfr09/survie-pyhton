from ASCII.ascii_falaise_ou_littoral import ascii_falaise_ou_littoral
from OUTILS.confort_jeu import passer_suite

def page24(gameState: dict) -> int:
    res: int = -2
    passer_suite()
    
    print("=== JOUR 3 ===")
    print("Troisième matin de survie sur l'île. Tu trouve une noix de coco et tu reprend des forces")
    print("Tu dois choisir une stratégie pour tenter de quitter l'île.")
    gameState["energie"] += 10
    gameState["vie"] += 10
    ascii_falaise_ou_littoral()
    print("1 - Rejoindre la falaise pour préparer un signal de détresse")
    print("2 - Longer le littoral pour construire une embarcation")
    choix: str = ""
    while choix not in ("1", "2"):
        choix = input("> ").strip()
        if choix not in ("1", "2"):
            print("Choix invalide. Saisis 1 ou 2.")

    if choix == "1":
        res = 25
    else:
        res = 26
    return res
