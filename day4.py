from tools.utilities import *

#with open('data/day04_test.txt', 'r') as file:
with open('data/day04.txt', 'r') as file:
    string = file.read()

lines = string.splitlines()

colours ='roygbv'



def instructions_needed(pattern):
    for interval in range(1,len(pattern)+1):
        i_works = True
        for offset in range(interval):
            c = pattern[offset::interval]
            cs =set(c)
            cs.discard('?')
            if len(cs) > 1:
                i_works=False
                break
        if i_works:
            return interval
    raise Exception("nothing works")
                
res1 = 0

for l in lines:
    res1 += instructions_needed(l)


print(f"result part 1: {res1}")

part2string = ''.join(lines)
res2 = instructions_needed(part2string)

print(f"result part 2: {res2}")
