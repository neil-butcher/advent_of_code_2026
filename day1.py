from tools.utilities import *
from collections import Counter

#with open('data/day01_test.txt', 'r') as file:
with open('data/day01.txt', 'r') as file:
     string = file.read()

lines = string.splitlines()

print(lines)

ints = [int(l) for l in lines]

c = Counter(ints)

d= c.most_common()

print()

print(c.most_common(3))

res1 = d[0][0]*d[1][0]*d[2][0]

print(f"result part 1: {res1}")
d.reverse()

res2 = d[0][0]*d[1][0]*d[2][0]

print(f"result part 2: {res2}")
