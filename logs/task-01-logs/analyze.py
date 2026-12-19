from dataclasses import dataclass

@dataclass
class LogEntry:
    ip: str
    method: str
    status: int
    path: str
    protocol: str

def parse_line(line):
    l = line.split()
    entry = LogEntry(ip=l[0], method=l[5], status=l[8], path=l[6], protocol=l[7])
    return entry
class FAS: # finde all statuses
    def __init__(self):
        self.count = 0
        self.statuses = {}

    def cycle_for_statuses(self):
        with open("access.log", "r", encoding="utf8") as file:
            for line in file:
                entry = parse_line(line)
                self.count += 1
                if entry.status not in self.statuses:
                    self.statuses[entry.status] = 1
                else:
                    self.statuses[entry.status] +=1

class FTFURL: #finde top five url
    def __init__(self):
        self.url = {}
        self.count = 0

    def top_five(self):
        with open("access.log", "r", encoding="utf8") as file:
            for line in file:
                entry = parse_line(line)
                url = entry.method+entry.path+entry.protocol
                if url not in self.url:
                    self.url[url] = 1
                    self.count += 1
                else:
                    self.url[url] += 1
        top_url = sorted(self.url.items(), key=lambda item: item[1], reverse=True)
        return top_url[:5]
    
    def total_distinct_url(self):
        return self.count

class FTFIP: # finde top five ip
    def __init__(self):
        self.ips = {}

    def top_five(self):
        with open("access.log", "r", encoding="utf8") as file:
            for line in file:
                entry = parse_line(line)
                if entry.ip not in self.ips:
                    self.ips[entry.ip] = 1
                else:
                    self.ips[entry.ip] += 1
        top_five_ip = sorted(self.ips.items(), key=lambda item: item[1], reverse=True)
        return top_five_ip[:5]

class FIP: #finde ip
    def __init__(self, ip):
        self.ip = ip

    def cycle_for_ip(self, order):
        with open("access.log", "r", encoding="utf8") as file:
            for line in file:
                entry = parse_line(line)
                if self.ip == entry.ip:
                    if order == 1:
                        return True
                    else:
                        return entry
            else:
                return False
class FSFIP(FIP):#finde status for ip
    def __init__(self, ip):
        super().__init__(ip)
        self.statuse = None
    
    def finde_status_for_ip(self, order): 
        if self.cycle_for_ip(order) == True:
            print("1")
        else:
            print("0")

fu = FTFURL()
ft = FTFIP()
fs = FSFIP("45.155.205.233")         
f = FAS()
f.cycle_for_statuses()
print(f"Total statuses:{f.count}")
print(f"fsfpi:{fs.finde_status_for_ip(1)}")
print("-"*30)
for url, amount in fu.top_five():
    print(f"{url} --- {amount}")
print(f"Total distinct URL:{fu.count}")
print("-"*30)
for ip, amount in ft.top_five():
    print(f"{ip} --- {amount}")
print("-"*30)
print("Statuses-amount")
for i in f.statuses:
    print(f"{i}: {f.statuses[i]}")