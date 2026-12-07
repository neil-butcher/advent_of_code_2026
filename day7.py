from tools.utilities import *
from collections import defaultdict

use_test = False
filename = 'data/day07_test.txt' if use_test else 'data/day07.txt'
with open(filename, 'r') as file:
    string = file.read()

lines = string.splitlines()

print(lines)

items ={}

for l in lines:
    item = l.split()[0]
    items[item] = l

print(items)

items_references = defaultdict(set)

for l in lines:
    ls=l.split()
    if ls[2] == "between":
        items_references[ls[3]].add(l)
        items_references[ls[5]].add(l)
    if len(ls)>=5 and ls[3] =="from":
        items_references[ls[4]].add(l)
    

attempting = []
def resolve_item(item):
    if item in attempting:
        raise Exception(f"recursive: {attempting}")
    attempting.append(item)
    try:
        if item in items:
            l= items[item].split()
            if l[2] == "between" and l[3] not in attempting and l[5] not in attempting:
                a = resolve_item(l[3])
                b = resolve_item(l[5])
                return (a[0]+b[0])/2,  (a[1]+b[1])/2

            elif len(l)>=5 and l[3] =="from" and l[4] not in attempting:
                ints = extract_integers(items[item])
                start = resolve_item(l[4])
                return start[0]+ints[0], start[1]+ints[1]

            elif l[2] == "at":
                ints = extract_integers(items[item])
                return ints[0], ints[1]

        elif item in items_references:
            for l in items_references[item]:
                ls = l.split()
                if len(ls)>=5 and ls[3] =="from" and ls[4] == item and ls[0] not in attempting:
                    ints = extract_integers(items[item])
                    start = resolve_item(ls[0])
                    return start[0]-ints[0], start[1]-ints[1]
                if ls[2] == "between" and ls[3]==item and ls[0] not in attempting and ls[5] not in attempting:
                    mid = resolve_item(ls[0])
                    start = resolve_item(ls[5])
                    return 2*mid[0]-start[0], 2*mid[1]-start[1]
                if ls[2] == "between" and ls[5]==item and ls[0] not in attempting and ls[3] not in attempting:
                    mid = resolve_item(ls[0])
                    start = resolve_item(ls[3])
                    return 2*mid[0]-start[0], 2*mid[1]-start[1]
            raise Exception(f"reference not understood {item}")
        else:
            raise Exception(f"no item {item}")
    finally:
        attempting.remove(item)

print(resolve_item("SHOVEL"))

res1 = resolve_item("SHOVEL")

print(f"result part 1: {res1}")

res2 = resolve_item("X")

print(f"result part 2: {res2}")