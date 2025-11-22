from app.classes.Personnage import Personnage

class WhiteMagician(Personnage):
    
    def __init__(self, round = "Joueur 1"):
        super().__init__(
            name = "Gandalf le blanc",
            strike = [
                {"name": "Lumière de Valinor", "power": 22, "exp": 3},
                {"name": "Flamme d’Anor", "power": 27, "exp": 4},
                {"name": "Jugement d’Ilúvatar", "power": 22, "exp": 5}
            ],
            round = round
        )
    