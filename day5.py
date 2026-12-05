from itertools import product

use_test = False
filename = 'data/day05_test.txt' if use_test else 'data/day05.txt'
with open(filename, 'r') as file:
    string = file.read()

lines = string.splitlines()

print(int(oct(123)[2:]))
print(lines)

t1=lambda a: 9 if a ==0 else int(str(a)+'9')
t2=lambda a: a*9
t3=lambda a: a//2
t4=lambda a: int(str(a).replace('1','9'))
t5=lambda a: int(oct(a)[2:])
t6=lambda a: 0 if a<10 else int(str(a)[:-1])

test_ops =[t1,t2,t3,t4,t5,t6]

a1 = lambda a: int(str(a).replace('1','9'))
a2 = lambda a: a*7
a3 = lambda a: int(oct(a)[2:])
a4 = lambda a: int(str(a).replace('0','9'))
a5 = lambda a: 3 if a ==0 else int(str(a)+'3')
a6 = lambda a: 0 if a<10 else int(str(a)[:-1])
a7 = lambda a: a*9
a8 = lambda a: a//2
a9 = lambda a: 6 if a ==0 else int(str(a)+'6')

ops =[a1,a2,a3,a4,a5,a6,a7,a8,a9]





reachable_numbers = set([0])



for p1,p2,p3 in product(ops,repeat=3):
    x=p3(0)
    print(x)
    x=p2(x)
    x=p1(x)

    reachable_numbers.add(x)


res1 = sum(reachable_numbers)

print(f"result part 1: {res1}")



reachable_numbers2 = set([0])
res2 = -1

while sum(reachable_numbers2)>res2:
    res2 = sum(reachable_numbers2)
    for o in ops:
        for a in list(reachable_numbers2):
            x = o(a)
            if(len(str(x))<5):
                reachable_numbers2.add(x)
    print(sum(reachable_numbers2))



print(f"result part 2: {res2}")
