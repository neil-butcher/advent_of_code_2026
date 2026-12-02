from collections  import Counter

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

c =Counter(string)


res2 = (6*c['r']-1+6*c['v']-1+6*c['b']-1+6*c['g']-1+6*c['y']-1+6*c['o'])

print(f"result part 2: {res2}")
