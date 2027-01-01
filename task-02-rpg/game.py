import random

class ItemNotFoundError(Exception):
    pass
class Potion:
    def __init__(self, name_potin, healf_amount):
        self.name_potion = name_potin
        self.healf_amount = healf_amount

    def __str__(self):
        return f"{self.name_potion} (+{self.healf_amount} HP)"

class Inventory:
    def __init__(self):
        self.items = dict()

    def add(self, potion: Potion):
        if potion.name_potion in self.items:
            self.items[potion.name_potion].append(potion)
            return f"You added potion"
        else:
            self.items[potion.name_potion] = [potion]
            return f"You added potion"
        
    def take(self, name: str) -> Potion:
        if name in self.items:
            xyz_potions: list = self.items[name]
            if len(xyz_potions) > 1:           
                return xyz_potions.pop(0)
            elif len(xyz_potions) == 1:
                temp_pos = xyz_potions.pop(0)
                self.items.pop(name)
                return temp_pos
            else:
                raise ItemNotFoundError() 
        else:
            raise ItemNotFoundError()

    def __str__(self):
        parts = [f"{name}: x{len(objs)}" for name, objs in self.items.items()]
        return "\n".join(parts)
       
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

    def heal(self, amount) -> int:
        s_hp = self.hp
        self.hp += amount
        if self.hp >= self.max_hp:
            self.hp = self.max_hp
            healed = self.hp - s_hp
            return healed
        else:
            return amount
         

    def drink(self, name):
        try:
            potion = self.inventory.take(name)
            return self.heal(potion.healf_amount)
        except ItemNotFoundError:
            return f"You haven't this potion"
            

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
rapira = Weapon("rapira", 1, 3)
mlynic = Weapon("mlynic", 10, 11)
p1 = Potion("Small potion", 5)
p2 = Potion("Big potion", 10)
artur.equip(rapira)
print(f"{artur.name} take {artur.weapon}")
print(f"{artur.inventory.add(p1)}")
print(f"{artur.inventory.add(p1)}")
print(f"{artur.inventory.add(p2)}")
borys.equip(knife)
print(f"{borys.name} take {borys.weapon}")

print(artur.inventory)
    
while artur.is_alive() and borys.is_alive():  
    print(f"{artur.name} б'є {borys.name} на {artur.attack(borys)}. {borys}")
    if not borys.is_alive():
        print(f"{borys.name} впав. {artur.name} Won")
        break
    else:
        print(f"{borys.name} б'є {artur.name} на {borys.attack(artur)}. {artur}")

        if not artur.is_alive():
            print(f"{artur.name} впав. {borys.name} Won")
            break
        print(f"{artur} healed: {artur.drink(p1.name_potion)} HP")
        print(f"{artur} healed: {artur.drink(p2.name_potion)} HP")
        print(f"{artur}")