import random

class Weapon:
    def __init__(self, name, min_damage, max_damage):
        self.name = name
        self.min_damage = min_damage
        self.max_damage = max_damage

    def roll_damage(self):
        return random.randint(self.min_damage, self.max_damage)

    def __str__(self):
        return f"{self.name} |{self.min_damage} - {self.max_damage}|"
    
class Charater:
    def __init__(self, name, hp, manual_damage):
        self.name = name
        self.hp = hp
        self.manual_damage = manual_damage
        self.weapon = None

    def attack(self, target):
        if self.weapon == None:      
            damage = random.randint(1,3)
            return target.take_damage(damage)
        else:
            return target.take_damage(self.weapon.roll_damage())
        

    def take_damage(self, amount):
        if amount < 0:
            amount = 0
        if amount < self.hp:
            self.hp -= amount
        elif amount == self.hp:
            self.hp -= amount     
        else:
            self.hp = 0
        return amount

    def is_alive(self):
        if self.hp > 0:
            return True
        else:
            return False

    def equip(self, weapon):
        self.weapon = weapon

    def __str__(self):
        return f"{self.name} (HP: {self.hp}, {self.weapon})"

artur = Charater("artur", 10, 1)
borys = Charater("borys", 10, 2)
knife = Weapon("knife", 1, 4)
rapira = Weapon("rapira", 5, 9)
mlynic = Weapon("mlynic", 10, 11)
artur.equip(rapira)
borys.equip(knife)
print(f"{artur.name} бере {artur.weapon}")
print(f"{borys.name} бере {borys.weapon}")

while artur.is_alive() and borys.is_alive():  
    print(f"{artur.name} б'є {borys.name} на {artur.attack(borys)}. {borys}")
    if not borys.is_alive():
        print(f"{borys.name} впав. Переміг {artur.name}")
        break
    else:
        print(f"{borys.name} б'є {artur.name} на {borys.attack(artur)}. {artur}")
        if not artur.is_alive():
            print(f"{artur.name} впав. Переміг {borys.name}")
            break