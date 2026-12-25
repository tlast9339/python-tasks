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

def cycle_for_statuses():
    count = 0
    statuses = {}
    ips = {}
    top_five_url = {}
    with open("access.log", "r", encoding="utf8") as file:
        for line in file:
            entry = parse_line(line)
            url = entry.method+entry.path+entry.protocol
            count += 1
            if entry.status not in statuses:
                statuses[entry.status] = 1           
            else:
                statuses[entry.status] +=1
            if entry.ip not in ips:
                ips[entry.ip] = 1
            else:
                ips[entry.ip] +=1    
            if url not in top_five_url:
                top_five_url[url] = 1
            else:
                top_five_url[url] += 1  
    top_five_ip = sorted(ips.items(), key=lambda item: item[1], reverse=True)
    top_url = sorted(top_five_url.items(), key=lambda item: item[1], reverse=True)
    return top_five_ip[:5], statuses, top_url[:5], count

def space():
    print("-"*30)

top_five_ip, statuses, top_five_url, count = cycle_for_statuses()

print(count)
space()
for _ in statuses:
    print(f"{_}: {statuses[_]}")
space()
for _ in top_five_ip:
    print(f"{_[0]} --- {_[1]}")
space()
for _ in top_five_url:
    print(f"{_[0]} --- {_[1]}")