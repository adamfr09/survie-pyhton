def statut(gameState: dict) -> str:
	print("=== Statistiques du joueur ===")
	print(f"Faim : {gameState['faim']}")
	print(f"Vie : {gameState['vie']}")
	print("Inventaire :")

	if gameState['inventaire']:
		for objet in gameState['inventaire']:
			print(f"- {objet}")
	else:
		print("- Vide")
