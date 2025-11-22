from app.classes.WhiteMagician import WhiteMagician
from app.classes.WizardKing import WizardKing
from app.classes.FightManager import FightManager


def main():
    Gandalf = WhiteMagician()
    Angmar = WizardKing()
    
    start_fight = FightManager(Gandalf, Angmar)
    
    start_fight.start_game()
    

if __name__ == "__main__":
    main()