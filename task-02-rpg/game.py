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
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage
        self.weapon = None

    def attack(self, target, weapon):
        if not weapon:
            if target.weapon == None:      
                damage = random.randint(1,3)
                return target.take_damage(damage)
        else:
            return target.take_damage(weapon.roll_damage())
        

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
        return f"{self.name}: (HP {self.hp},"

a = Charater("a", 10, 1)
b = Charater("b", 10, 2)
k = Weapon("k", 1, 4)
r = Weapon("r", 5, 9)
m = Weapon("m", 10, 11)
print(f"{a.name} бере {r}")
print(f"{b.name} бере {k}")

while a.is_alive() and b.is_alive():  
    print(f"{a.name} б'є {b.name} на {a.attack(b, r)}. {b} {k.name})")
    if not b.is_alive():
        print(f"{b.name} впав. Переміг {a.name}")
        break
    else:
        print(f"{b.name} б'є {a.name} на {b.attack(a, k)}. {a} {r.name})")
        if not a.is_alive():
            print(f"{a.name} впав. Переміг {b.name}")
            break