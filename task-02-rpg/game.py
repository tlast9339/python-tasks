import random

class ItemNotFoundError(Exception):
    pass
class Potion:
    def __init_(self, name_potin, healf_amount):
        self.name_potion = name_potin
        self.healf_amount = healf_amount

    def __str__(self):
        return f"{self.name_potion} (+{self.healf_amount} HP)"

class Inventory:
    def __init__(self):
        self.items = {}

    def add(self, potion):
        if potion in self.items:
            self.items[potion].append(potion)
            return f"You added potion"
        else:
            self.items[potion] = [potion]
            return f"You added potion"
        
    def take(self, name):
        if name in self.items and len(self.items[name]) > 1:
            self.items[name].pop(0)
            return name
        if name in self.items and len(self.items[name]) == 1:
            self.items.pop(name)
            return name
        else:
            raise ItemNotFoundError()

    def __str__(self):
        if self.items:
            for _ in self.items:
                print(f"{_} --- {self.items[_]}")
       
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
        self.max_hp = hp
        self.weapon = None
        self.inventory = Inventory()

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

    def heal(self, amount):
        s_hp = self.hp
        self.hp += amount
        if self.hp >= self.max_hp:
            self.hp = self.max_hp
            healed = self.hp - s_hp
            return f"You healed {healed} HP"
        else:
            return f"You healed {amount} HP"
         

    def drink(self, name):
        try:
            potion = self.inventory.take(name)
        except ItemNotFoundError:
            return f"You haven't this potion"

        if potion == "Small potion":
            return self.heal(5)             
        if potion == "Big potion":
            return self.heal(10)
        
        
            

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
print(f"{artur.name} бере {artur.weapon}")
print(f"{artur.inventory.add("Small potion")}")
print(f"{artur.inventory.add("Small potion")}")
borys.equip(knife)
print(f"{borys.name} бере {borys.weapon}")


while artur.is_alive() and borys.is_alive():  
    print(f"{artur.name} б'є {borys.name} на {artur.attack(borys)}. {borys}")
    if not borys.is_alive():
        print(f"{borys.name} впав. Переміг {artur.name}")
        break
    else:
        print(f"{borys.name} б'є {artur.name} на {borys.attack(artur)}. {artur}")
        print(artur.drink("Big potion"))
        print(artur.drink("Small potion"))
        print(f"{artur}")

        if not artur.is_alive():
            print(f"{artur.name} впав. Переміг {borys.name}")
            break