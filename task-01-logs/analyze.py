class Fas:
    def __init__(self):
        self.count = 0
        self.statuses = {}

    def cycle_for_statuses(self):
        with open("access.log", "r", encoding="utf8") as file:
            for line in file:
                n = line.split()
                self.count += 1
                self.statuses[n[8]] = 0

    def cycle_for_counting_statuses(self):
        with open("access.log", "r", encoding="utf8") as file:
            for line in file:
                n = line.split()
                if n[8] in self.statuses:
                    self.statuses[n[8]] += 1

f = Fas()
f.cycle_for_statuses()    
f.cycle_for_counting_statuses()

print(f"Total statuses:{f.count}")
print("-"*30)
print("Statuses-amount")
for i in f.statuses:
    print(f"{i}:{f.statuses[i]}")
