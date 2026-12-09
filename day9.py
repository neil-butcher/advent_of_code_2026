from tools.utilities import *

use_test = False
filename = 'data/day09_test.txt' if use_test else 'data/day09.txt'
with open(filename, 'r') as file:
    string = file.read()

lines = string.splitlines()

rows = len(lines)
cols = len(lines[0])

sys.setrecursionlimit(1500000000)

grid = list()
blocks = 0

for i,line in enumerate(lines):
    grid.append(list())
    for j, c in enumerate(line):
        grid[i].append(c)
        if c == '#':
            blocks +=1


def options(i,j):
    if grid[i][j] != '.':
        return (grid[i][j],)
    result = set(['|', '-', 'F', '7' ,'L' ,'J'])
    try:
        c = grid[i-1][j]
        blocked_above = c in('-','#','L', 'J') or i == 0
        certain_above = c != '.' and not blocked_above
    except IndexError:
        blocked_above = True
        certain_above=False
    if blocked_above:
        result.discard('|',)
        result.discard('L',)
        result.discard('J')
    if certain_above:
        result.discard('-',)
        result.discard('F',)
        result.discard('7')

    try:
        c = grid[i+1][j]
        blocked_below = c in('-','#','7', 'F')
        certain_below = c != '.' and not blocked_below
    except IndexError:
        blocked_below = True
        certain_below = False
    if blocked_below:
        result.discard('|',)
        result.discard('7',)
        result.discard('F')
    if certain_below:
        result.discard('-',)
        result.discard('J',)
        result.discard('L')
    try:
        c = grid[i][j-1]
        blocked_left = c in('|','#','7', 'J') or j == 0
        certain_left = c != '.' and not blocked_left
    except IndexError:
        blocked_left = True
        certain_left = False
    if blocked_left:
        result.discard('-',)
        result.discard('J',)
        result.discard('7')
    if certain_left:
        result.discard('|',)
        result.discard('F',)
        result.discard('L')
    try:
        c = grid[i][j+1]
        blocked_right = c in('|','#','F', 'L')
        certain_right = c != '.' and not blocked_right
    except IndexError:
        blocked_right = True
        certain_right = False
    if blocked_right:
        result.discard('-',)
        result.discard('F',)
        result.discard('L')
    if certain_right:
        result.discard('|',)
        result.discard('7',)
        result.discard('J')
    return result

print (grid[0][2])
print(options(0,2))

changes = True
while changes:
    changes = False
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == '.':
                o = options(i,j)
                if len(o) == 0:
                    raise Exception(f"No option {i}, {j}")
                if len(o) == 1:
                    grid[i][j] = o.pop()
                    changes = True

for l in grid:
    print(''.join(l))

def value(c):
    if c == '#':
        return 0
    if c == '|':
        return 2
    if c == '-':
        return 3
    if c == 'F':
        return 5
    if c == '7':
        return 7
    if c == 'L':
        return 11
    if c == 'J':
        return 13
    if c == '.':
        return 0
    raise Exception

def cost():
    sum = 0
    for i in range(rows):
        for j in range(cols):
            c= grid[i][j]
            cost =1+i+1000*j
            v = value(c)
            sum += cost*v

    return sum

res1 = cost()

#assert res1 == 1853455

print(f"result part 1: {res1}")

def closed_loop_len(a,b):
    s= list()
    open = False
    def next(i,j):
        if grid[i][j] == '|':
            yield (i-1,j)
            yield(i+1,j)
        elif grid[i][j] == 'F':
            yield(i,j+1)
            yield(i+1,j)
        elif grid[i][j] == '7':
            yield(i,j-1)
            yield(i+1,j)
        elif grid[i][j] == 'L':
            yield(i-1,j)
            yield(i,j+1)
        elif grid[i][j] == 'J':
            yield(i-1,j)
            yield(i,j-1)
        elif grid[i][j] == '-':
            yield(i,j-1)
            yield(i,j+1)
    unprocessed = [(a,b)]
    processed = []
    while len(unprocessed)>0:
        a, b = unprocessed.pop()
        processed.append((a,b))
        if grid[a][b] == '.':
            open = True
        for s in next(a,b):
            if s not in processed and s not in unprocessed:
                unprocessed.append(s)
    
    return None if open else len(processed)


unknowns = []
for i in range(rows):
    for j in range(cols):
        if  grid[i][j] == '.':
            unknowns.append((i,j))

# Solve the edge first to avoid trapping unreachable cells - reduces backtracking
unknowns.sort(key=lambda a: min(a[0],a[1], rows-a[0], cols-a[1]))


def recursive_solve(n):
    if n == len(unknowns):
        return True
    i,j = unknowns[n] 
    for o in options(i,j):
        grid[i][j] = o
        #If this forms a closed loop, early escape
        loop = closed_loop_len(i,j)
        if loop:
            if loop+blocks == rows*cols:
                return True
            continue
        if recursive_solve(n+1):
            return True
    grid[i][j] = '.'
    return False



sucess = recursive_solve(0)


print(sucess)
print(f"is one big circuit: {closed_loop_len(0,0)+blocks == rows*cols}")

for l in grid:
    print(''.join(l))

res2 = cost()

print(f"result part 2: {res2}")
