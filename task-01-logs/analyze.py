class Fas:
    def __init__(self):
        self.count = 0
        self.statuses = {}

    def cycle_for_statuses(self):
        with open("log.txt", "r", encoding="utf8") as file:
            for line in file:
                n = line.split()
                self.count += 1
                if n[8] not in self.statuses:
                    self.statuses[n[8]] = 0
                    self.statuses[n[8]] += 1
                else:
                    self.statuses[n[8]] += 1

f = Fas()
f.cycle_for_statuses()    



print(f"Total statuses:{f.count}")
print("-"*30)
print("Statuses-amount")
for i in f.statuses:
    print(f"{i}:{f.statuses[i]}")
