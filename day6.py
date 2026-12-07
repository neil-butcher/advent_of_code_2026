from tools.utilities import *
from collections import defaultdict

use_test = False
filename = 'data/day06_test.txt' if use_test else 'data/day06.txt'
with open(filename, 'r') as file:
    string = file.read()

lines = string.splitlines()


integer_lists = int_lists(lines)

connections = defaultdict(set)
for i in integer_lists:
    node = i[0]
    links = map(abs, i[1:])
    for n in set(links):
        connections[node].add(n)
        connections[n].add(node)

c_lengths = {n: len(v) for n,v in connections.items()}

corners =[]
for n,v in c_lengths.items():
    if v<=2:
        corners.append(n)


print(corners)

con_c ={k:v for k,v in connections.items()}
while 0 not in c_lengths.values():
    corners =[]
    for n,v in c_lengths.items():
        if v<=2:
            corners.append(n)
    for c in corners:
        con_c.pop(c)
    c_lengths = {n: len(v.intersection(con_c)) for n,v in con_c.items()}


print(con_c.keys())



center_node = [a for a in con_c.keys()][0]

positions = {}
filled_positions = {}

udlr = [ (-1,0),(0,1),  (0,-1), (1,0)]

positions[center_node] = 0,0
filled_positions[(0,0)] = center_node

def unfilled_corner(n,m):
    if n not in  positions:
        raise Exception('')
    if m not in  positions:
        raise Exception('')
    n_positon = positions[n]
    possibilities_n = set([(n_positon[0]+x, n_positon[1]+y) for x,y in udlr])
    m_positon = positions[m]
    possibilities_m = set([(m_positon[0]+x, m_positon[1]+y) for x,y in udlr])
    possibilities = possibilities_n.intersection(possibilities_m)
    assert len(possibilities) == 2
    answer = [p for p in possibilities if p not in filled_positions]
    assert len(answer) == 1
    return answer[0]


def unfilled_side(n):
    if n not in  positions:
        raise Exception('')
    n_positon = positions[n]
    possibilities_n = set([(n_positon[0]+x, n_positon[1]+y) for x,y in udlr])
    answer = [p for p in possibilities_n if p not in filled_positions]
    assert len(answer) == 1
    return answer[0]
    


center_node = 1352

#some trial and error on the order of what had to be opposite
for n, d in zip(connections[center_node], udlr):
    positions[n]= d
    filled_positions[d] = n

print(positions)

def add_node_2(n, active_connections):
    a = list(active_connections)
    assert len(a)==2
    position = unfilled_corner(a[0],a[1])
    positions[n] =position
    filled_positions[position] = n


def add_node_3(n):
    a = connections[n]
    print(a)
    assert len(a)==4
    position = unfilled_side(n)
    nn = [p for p in a if p not in positions]
    assert len(nn) == 1
    positions[nn[0]] =position
    filled_positions[position] = nn[0]


while True:
    for n, c in connections.items():
        if n not in positions:
            active=c.intersection(positions.keys())
            if len(active) == 2:
                add_node_2(n, active)

    print(positions)

    for n, c in connections.items():
        if n in positions:
            active=c.intersection(positions.keys())
            if len(active) == 3 and len(c)==4:
                add_node_3(n)
                
    print(positions)
    if 1 in positions and 2 in positions and 3 in positions and 2026 in positions:
        break

#print(positions[1])
#print(positions[2])
#print(positions[3])
#print(positions[2026])
#while len(positions)< len(connections):
#    for n, c in connections.items():
#        if n not in positions:
#            active=c.intersection(positions.values())
#            if len(active) == 2:
#                pass


locations = (47,30),(29,59),(56,35)
result_node = 2026


#some trial and error on the transformation here
ps = [positions[a] for a in [1,2,3,2026]]
print(ps)
ps = [(p[0],-p[1]) for p in ps]
print(ps)
ps = [(p[0]-ps[0][0]+locations[0][0],p[1]-ps[0][1]+locations[0][1]) for p in ps]
print(ps)





print(f"result part 1: {center_node}")

res2 = 0

print(f"result part 2: {ps[3]}")
