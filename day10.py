from tools.utilities import *
from tools.dijkstra import dijkstra, astar

use_test = False
filename = 'data/day10_test.txt' if use_test else 'data/day10.txt'
with open(filename, 'r') as file:
    string = file.read()


blocks = string.split("\n\n")

block_res =[]
block_res_2 =[]

for block in blocks:
    lines = block.splitlines()

    grid = []

    starts = []
    ends = []

    for i, l in enumerate(lines):
        grid.append([])
        for j,c in enumerate(l):
            grid[i].append(c)
            if c =='S':
                ends.append((i,j))
            elif c == '@':
                starts.append((i,j))

    starts = tuple(starts)
    ends = tuple(ends)
    print(starts)
    print(ends)


    def adjacencies(s):
            for di,dj in udlr:
                new_r = s[0]+di,s[1]+dj
                if grid[new_r[0]][new_r[1]] != '#':
                    yield 1, new_r

    dijkstra_solutions =[]

    br = 0
    for s,e in zip(starts, ends):
        d = dijkstra(adjacencies,e)
        dijkstra_solutions.append(d)
        br += d[s]

    def adj(r,delta):
        new_r = r[0]+delta[0],r[1]+delta[1]
        if grid[new_r[0]][new_r[1]] == '#':
            return r
        else:
            return new_r
    
    def adjacencies_part_2(s):
            for delta in udlr:
                yield 1, tuple(adj(r,delta) for r in s)

    def heuristic(s):
         res =[]
         for location,d in zip(s, dijkstra_solutions):
              res.append(d[location])
         return max(res)


    d = astar(adjacencies_part_2,starts, ends, heuristic)


    br_2 = d[ends]
    print(br_2)

    block_res.append(br)
    block_res_2.append(br_2)


res1 = block_res[0]*block_res[1]*block_res[2]*block_res[3]*block_res[4]

print(block_res)
print(f"result part 1: {res1}")

print(block_res_2)
res2 = block_res_2[0]*block_res_2[1]*block_res_2[2]*block_res_2[3]*block_res_2[4]

print(f"result part 2: {res2}")
