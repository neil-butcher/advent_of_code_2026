from tools.utilities import *
from collections import defaultdict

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

positions = {}

def position(n):
    if root_node(n) in positions:
        return positions[root_node(n)]
    return None

def set_position(n, p):
    if root_node(n) not in positions:
        positions[root_node(n)] = p
    else:
        raise Exception()




for n,p in at_rules:
    set_position(n, p)

len_pos = len(positions)-1
while len(positions)>len_pos:
    len_pos = len(positions)
    for fr in list(from_rules):
        dest, source, offset = fr
        pd = position(dest)
        ps = position(source)
        if pd is None and ps is not None:
            p = ps[0]+offset[0], ps[1]+offset[1]
            set_position(dest, p)
            from_rules.remove(fr)
        if pd is not None and ps is None:
            p = pd[0]-offset[0], pd[1]-offset[1]
            set_position(source, p)
            from_rules.remove(fr)
    for br in list(bet_rules):
        a,b,c= br
        pa = position(a)
        pb = position(b)
        pc = position(c)
        if pa is None and pb is not None and pc is not None:
            p=(pb[0]+pc[0])/2,  (pb[1]+pc[1])/2
            set_position(a, p)
            bet_rules.remove(br)
        if pa is not None and pb is None and pc is not None:
            p=2*pa[0]-pc[0],  2*pa[1]-pc[1]
            set_position(b, p)
            bet_rules.remove(br)
        if pa is not None and pb is not None and pc is None:
            p=2*pa[0]-pb[0],  2*pa[1]-pb[1]
            set_position(c, p)
            bet_rules.remove(br)


ps= [position(n) for n in roots]
ps = [p for p in ps if p is None]

print(len(ps))
print(len(bet_rules))
print(len(from_rules))

#print(position('SHOVEL'))



#print(position('WDVT'))
#print(position('TWPTD'))

print(position('X'))