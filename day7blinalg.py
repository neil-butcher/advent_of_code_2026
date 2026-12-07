from tools.utilities import *
from collections import defaultdict
import numpy as np

use_test = False
filename = 'data/day07_test.txt' if use_test else 'data/day07.txt'
with open(filename, 'r') as file:
    string = file.read()

lines = string.splitlines()


at_rules = []
from_rules = []
bet_rules = []
nodes = set()

for line in lines:
    l= line.split()
    if l[2] == "between":
        bet_rules.append((l[0], l[3],l[5]))
        nodes.add(l[0])
        nodes.add(l[3])
        nodes.add(l[5])
    elif l[3] =="from":
        ints = extract_integers(line)
        from_rules.append((l[0], l[4],ints))
        nodes.add(l[0])
        nodes.add(l[4])
    elif l[2] == "at":
        ints = extract_integers(line)
        at_rules.append((l[0], ints))
        nodes.add(l[0])
        
    else:
        raise Exception()
        
print(at_rules)
print(from_rules)
print(bet_rules)
print(len(nodes))

root_nodes = {n:n for n in nodes}
def root_node(n):
    if root_nodes[n] == n:
        return n
    return root_nodes[root_nodes[n]]

def match_root(n, m):
    if root_node(n)==root_node(m):
        return
    root_nodes[root_node(n)]=root_node(m)
    

#find_matches

root_len = len(nodes)+1
roots = set(root_node(n) for n in nodes)
while root_len> len(roots):
    root_len = len(roots)
    print(root_len)
    for br1 in bet_rules:
        a1,b1,c1 = br1
        for br in list(bet_rules):
            if br==br1:
                continue
            a2, b2, c2 = br
            if(root_node(b1) ==root_node(b2) and root_node(c1) ==root_node(c2)):
                match_root(a1, a2)
                bet_rules.remove(br)
            elif(root_node(b1) ==root_node(c2) and root_node(c1) ==root_node(b2)):
                match_root(a1, a2)
                bet_rules.remove(br)
            elif(root_node(a1) ==root_node(a2) and root_node(b1) ==root_node(b2)):
                match_root(c1, c2)
                bet_rules.remove(br)
            elif(root_node(a1) ==root_node(a2) and root_node(c1) ==root_node(c2)):
                match_root(b1, b2)
                bet_rules.remove(br)
            elif(root_node(a1) ==root_node(a2) and root_node(b1) ==root_node(c2)):
                match_root(b2, c1)
                bet_rules.remove(br)
            elif(root_node(a1) ==root_node(a2) and root_node(c1) ==root_node(b2)):
                match_root(b1, c2)
                bet_rules.remove(br)

    roots = set(root_node(n) for n in nodes)

print(len(roots))

nodes = [n for n in roots]



n_costraints = len(at_rules)+len(from_rules)+len(bet_rules)     
target_x = np.zeros(n_costraints, dtype=int)
target_y = np.zeros(n_costraints, dtype=int)   
A_x = np.zeros((n_costraints, len(nodes)), dtype=int)     
A_y = np.zeros((n_costraints, len(nodes)), dtype=int)

for i, rule in enumerate(at_rules):
    j = i
    n= nodes.index(root_node(rule[0]))
    A_x[j,n] = 1
    A_y[j,n] = 1
    target_x[j] = rule[1][0]
    target_y[j] = rule[1][1]

for i, rule in enumerate(from_rules):
    j = len(at_rules)+i
    n= nodes.index(root_node(rule[0]))
    m= nodes.index(root_node(rule[1]))
    A_x[j,n] = 1
    A_y[j,n] = 1
    A_x[j,m] = -1
    A_y[j,m] = -1
    target_x[j] = rule[2][0]
    target_y[j] = rule[2][1]

for i, rule in enumerate(bet_rules):
    j = len(at_rules)+len(from_rules)+i
    n= nodes.index(root_node(rule[0]))
    m= nodes.index(root_node(rule[1]))
    k= nodes.index(root_node(rule[2]))
    A_x[j,n] = 2
    A_y[j,n] = 2
    A_x[j,m] = -1
    A_y[j,m] = -1
    A_x[j,k] = -1
    A_y[j,k] = -1


res_x = np.linalg.lstsq(A_x, target_x)[0]
res_y = np.linalg.lstsq(A_y, target_y)[0]


idx = nodes.index(root_node('SHOVEL'))
res1 = int(round(res_x[idx])),int(round(res_y[idx]))

print(f"result part 1: {res1}")

idx = nodes.index(root_node('X'))
res2 = int(round(res_x[idx])),int(round(res_y[idx]))

print(f"result part 2: {res2}")