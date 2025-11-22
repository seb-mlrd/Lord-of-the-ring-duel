import random, time
from app.utils.utils import typeWriter
from app.utils.constants import colors, emoji

class FightManager():

    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
    
    def select_first_player(self):
        joueur = random.choice([self.player1, self.player2])
        adversaire = self.player2 if joueur == self.player1 else self.player1
        return joueur, adversaire
     
    def end_game(self):
        if(self.player1.life <= 0):
            typeWriter(f'{colors["RED"]}{emoji["DEATH"]} {self.player1.name} est mort{colors["RESET"]}, {colors["GREEN"]}{emoji["MAGIC"]}{self.player2.name} à gagné !!')
        else:
            typeWriter(f'{colors["RED"]}{emoji["DEATH"]} {self.player2.name} est mort{colors["RESET"]}, {colors["GREEN"]}{emoji["MAGIC"]}{self.player1.name} à gagné !!')
    
    def summary_round(self, number_round):
        print()
        typeWriter(f'{colors["BLUE"]}--- Résumé du tour {number_round} ---{colors["RESET"]}')
        typeWriter(f'{self.player1.name} - Vie: {self.player1.life} - Exp: {self.player1.exp} - Dégats: {self.player1.damage}')
        typeWriter(f'{self.player2.name} - Vie: {self.player2.life} - Exp: {self.player2.exp} - Dégats: {self.player2.damage}')
        typeWriter(f'{colors["BLUE"]}----------------------{colors["RESET"]}')
        print()
        
    def start_game(self):
        joueur, adversaire = self.select_first_player()
        typeWriter(f'Le joueur qui commence est : {joueur.name} !')
        number_round = 1
        
        while True:
            typeWriter(f'Tour {number_round}')
            joueur.struck(adversaire, random.choice(joueur.strike))
            if adversaire.damage >= adversaire.life:
                self.end_game()
                break
            self.summary_round(number_round)
            number_round += 1
            time.sleep(3)
            joueur, adversaire = adversaire, joueur
            
            