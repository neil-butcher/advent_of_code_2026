from tools.utilities import *
from collections import Counter
from math import prod

#with open('data/day01_test.txt', 'r') as file:
with open('data/day01.txt', 'r') as file:
     string = file.read()

lines = string.splitlines()

ints = [int(l) for l in lines]

c = Counter(ints)

items_sorted_by_abundance = [i[0] for i in c.most_common()]

res1 = math.prod(items_sorted_by_abundance[:3])
print(f"result part 1: {res1}")

res2 =  math.prod(items_sorted_by_abundance[-3:])
print(f"result part 2: {res2}")
