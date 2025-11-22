from app.classes.Personnage import Personnage

class WizardKing(Personnage):
    
    def __init__(self, round = "Joueur 2"):
        super().__init__(
            name = "Le Roi-Sorcier d'Angmar",
            strike = [
                {"name": "L’Agonie de Minas Morgul", "power": 24, "exp": 3},
                {"name": "Lame des Neuf Enfers", "power": 29, "exp": 4},
                {"name": "Souffle du Nazgûl", "power": 18, "exp": 2}
            ],
            round = round
    )