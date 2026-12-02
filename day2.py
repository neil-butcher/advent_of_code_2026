

#with open('data/day02_test.txt', 'r') as file:
with open('data/day02.txt', 'r') as file:
    string = file.read()


colours ='roygbv'
def colour_at_i(i):
    return colours[i%6]

current_position = 0
for c in string:
    current_position =current_position+1
    while colour_at_i(current_position) != c:
        current_position =current_position+1

res1 = current_position

print(f"result part 1: {res1}")

#each step to the same colour costs 6 
#each step to the furthest new colour costs 1 less
#we transition to a new colour 5 times (assume all colours used)

res2 = 6*len(string)-5

print(f"result part 2: {res2}")
