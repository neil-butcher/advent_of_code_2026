from tools.utilities import *

#with open('data/day04_test.txt', 'r') as file:
with open('data/day04.txt', 'r') as file:
    string = file.read()

lines = string.splitlines()

colours ='roygbv'



def instructions_needed(pattern):
    for i in range(1,len(pattern)+1):
        i_works = True
        for j in range(i):
            c = pattern[j::i]
            cs =set(c)
            try:
                cs.remove('?')
            except:
                pass
            if len(cs) > 1:
                i_works=False
        if i_works:
            return i
    raise Exception("nothing works")
                
res1 = 0

for i in lines:
    res1+=instructions_needed(i)


print(f"result part 1: {res1}")

s1 = ''.join(lines)
res2 = instructions_needed(s1)

print(f"result part 2: {res2}")
