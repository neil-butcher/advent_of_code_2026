from tools.utilities import *
from tools.sparse_gauss_eliminator import gauss_eliminate_sparse_rows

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


#build a sparse matrix - complex for x and y
sparse_matrix_rows =[]
for node, ints in at_rules:
    cmplx = complex(ints[0], ints[1])
    row = {node:1, 'result':cmplx}
    sparse_matrix_rows.append(row)
for destination,source, ints in from_rules:
    cmplx = complex(ints[0], ints[1])
    row = {source:-1, destination: 1, 'result':cmplx}
    sparse_matrix_rows.append(row)
for node, left, right in bet_rules:
    row = {node:2, left: -1, right:-1}
    sparse_matrix_rows.append(row)

#perform gaussian elimination
results = gauss_eliminate_sparse_rows(sparse_matrix_rows, 'result')
print(results['SHOVEL'])
print(results['X'])

res1= f"{int(results['SHOVEL'].real)},{int(results['SHOVEL'].imag)}"
print(f"result part 1: {res1}")

res2= f"{int(results['X'].real)},{int(results['X'].imag)}"
print(f"result part 1: {res2}")