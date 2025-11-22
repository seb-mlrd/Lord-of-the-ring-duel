from abc import ABC
import random
from app.utils.utils import typeWriter
from app.utils.constants import colors, emoji
class Personnage(ABC):
    
    def __init__(self, name: str, strike: list, round) -> None:
        self.__name = name
        self.__life = 100
        self.__strike = strike
        self.__exp = 0
        self.__damage = 0
        self.round = round
        
    @property
    def name(self):
        return self.__name
        
    @name.setter
    def name(self, newName):
        if not isinstance(newName, str) or newName == "":
            raise ValueError('Le nom doit être une chaine valide')    
        self.__name = newName
    
    @property
    def life(self):
        return self.__life
    
    @life.setter
    def life(self, newLife):
        if newLife < 0:
            newLife = 0
        self.__life = newLife
    
    @property
    def strike(self):
        return self.__strike

    @strike.setter
    def strike(self, newStrike):
        if not isinstance(newStrike, list) or len(newStrike) < 2:
            raise ValueError('La liste de frappes doit contenir au moins 2 attaque')
        self.__strike = newStrike
        
    @property
    def exp(self):
        return self.__exp
        
    @exp.setter
    def exp(self, newExp):
        if newExp < 0:
            newExp = 0
        self.__exp = newExp
    
    @property
    def damage(self):
        return self.__damage
    
    @damage.setter
    def damage(self, newDamage):
        if newDamage < 0:
            newDamage = 0
        self.__damage = newDamage
    
    
    def struck(self, cible, strenght):
        
        typeWriter(f'{colors["BLUE"]}{emoji["SWORD"]} {self.name} attaque {cible.name} avec l\'attaque: {strenght["name"]} !!!')
        
        if cible.dodge():
            typeWriter(f'{colors["YELLOW"]}{emoji["SHIELD"]} {cible.name} à esquivé l\'attaque{colors["RESET"]}')
        else:
            cible.receives_damage(self, strenght)
    
    def dodge(self):
        return random.random() < 0.3        
        
    def receives_damage(self, enemy, strenght):
        self.__life -= strenght["power"]
        enemy.exp += strenght["exp"]
        self.__damage += strenght["power"] + enemy.__exp
        
        typeWriter(f'{colors["RED"]}{emoji["HIT"]} {self.__name} reçoit {strenght["power"]} dégat !! Il lui reste {self.__life} point de vie{colors["RESET"]}')