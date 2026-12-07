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

    

def resolve_item(item):
        if item in items:
            l= items[item].split()
            if l[2] == "between":
                a = resolve_item(l[3])
                b = resolve_item(l[5])
                return (a[0]+b[0])/2,  (a[1]+b[1])/2

            elif len(l)>=5 and l[3] =="from":
                ints = extract_integers(items[item])
                start = resolve_item(l[4])
                return start[0]+ints[0], start[1]+ints[1]

            elif l[2] == "at":
                ints = extract_integers(items[item])
                return ints[0], ints[1]
        else:
            raise Exception(f"no item {item}")

print(resolve_item("SHOVEL"))

res1 = resolve_item("SHOVEL")

print(f"result part 1: {res1}")

res2 = resolve_item("X")

print(f"result part 2: {res2}")