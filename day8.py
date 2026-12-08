from tools.utilities import *

use_test = False
filename = 'data/day08_test.txt' if use_test else 'data/day08.txt'
with open(filename, 'r') as file:
    string = file.read()

lines = string.splitlines()

seed = lines[0].split()[1]
print(seed)
start = int(lines[1].split()[2])
print(start)
length = int(lines[2].split()[2])
print(seed)

#integer_lists = int_lists(lines)
#print(integer_lists)

string = seed
i=0
while len(string)<(start+length):
    addition= string[i:i+i+1]
    string = string + addition[::-1]
    print(string)
    i += 1




res1 = string[start-1:(start+length)-1]

print(f"result part 1: {res1}")


def character_at(i):
    if (i< len(seed)):
        return seed[i]
    which_step = 0 
    last_length =0
    length = len(seed)
    while length <= i:
        last_length = length
        which_step += 1
        length += which_step
    offset = i-last_length

    start = which_step-1
    end = start+which_step-1
    match_character = end-offset
    return character_at(match_character)

    
#print(character_at(5))
#print(character_at(6))
#print(character_at(7))
#print(character_at(8))
#print(character_at(9))
#print(character_at(10))
#print(character_at(11))

for i, c in enumerate(string):
    assert c == character_at(i)

r2 = [character_at(i) for i in range(100000000000000+start-1,(100000000000000+start+length)-1)]
res2 = ''.join(r2)

print(f"result part 2: {res2}")
