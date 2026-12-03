from tools.utilities import *

#with open('data/day03_test.txt', 'r') as file:
with open('data/day03.txt', 'r') as file:
    string = file.read()

lines = string.splitlines()

#print(lines)

trees = set()

for i, r in enumerate(lines):
    for j, c in enumerate(r):
        if c=='#':
            trees.add((i,j))

print(len(trees))

trees_list =list(trees)

res1 = 0
res2 = 0

for i,t1 in enumerate(trees_list):
    for j in range(i+1, len(trees)):
        t2= trees_list[j]
        for k in range(j+1, len(trees)):
            t3= trees_list[k]
            d12 = (t1[0]-t2[0],t1[1]-t2[1])
            d13 = (t1[0]-t3[0],t1[1]-t3[1])
            t4 = (t2[0]-d13[0],t2[1]-d13[1])
            if t4 in trees:
                if d12[0]==d13[1]==0 and d12[1]==d13[0]:
                    res1 += 1
                if d12[0]==-d13[1] and d12[1]==d13[0]:
                    res2 += 1
                if d12[0]==d13[1] and d12[1]==-d13[0]:
                    res2 += 1



print(f"result part 1: {res1}")


print(f"result part 2: {res2}")
