import random
class Charater:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    def attack(self, target):
        damage = self.damage + random.randint(-3,3)
        return target.take_damage(damage)
        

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

    def __str__(self):
        return f"Player {self.name}: HP {self.hp}"

a = Charater(input(), int(input()), int(input()))
b = Charater(input(), int(input()), int(input()))

while a.is_alive() and b.is_alive():  
    print(f"{a.name} б'є {b.name} на {a.attack(b)}")
    if not b.is_alive():
        print(f"{b.name} впав. Переміг {a.name}")
        break
    else:
        print(f"{b.name} б'є {a.name} на {b.attack(a)}")
        if not a.is_alive():
            print(f"{a.name} впав. Переміг {b.name}")
            break
    
