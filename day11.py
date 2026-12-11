from tools.utilities import *

use_test = False

filename = 'data/day11_test.txt' if use_test else 'data/day11.txt'
with open(filename, 'r') as file:
    string = file.read()

lines = string.splitlines()

def solve(s, lines):
    acc= s
    for l in lines:
        w = l.split()

        if len(w)>5 and w[7] == '<':
            if acc >= int(w[8]):
                continue
        
        if len(w)>5 and w[7] == '>':
            if acc <= int(w[8]):
                continue

        if w[3] == '+':
            acc += int(w[4])

        if w[3] == '-':
            acc = int(w[2])-acc
    return acc


res1 = solve(2026, lines)

print(f"result part 1: {res1}")

from tools.dfs import count_paths_dag, dfs


class Range:
    def __init__(self, lower= float('-inf'), upper= float('inf')) -> None:
        """lower is inclusive"""
        self.lower = lower
        self.upper = max(lower,upper)
        if lower is None or upper is None:
            raise Exception()

    def __repr__(self) -> str:
        return f" Range {self.lower} -> {self.upper}"
    def __str__(self) -> str:
        return f" Range {self.lower} -> {self.upper}"

    def add_op(self, value):
        return Range(self.lower-value, self.upper - value)
        
    def minus_op(self, value):
        #+1 to shift inclusivity
        return Range(value - self.upper+1, value - self.lower+1)

    def intersection(self, range):
        return Range(max(self.lower, range.lower), min(self.upper, range.upper))

    def size(self):
        return self.upper-self.lower


def join_ranges(ranges: list[Range]):
    result = []
    from collections import Counter
    s = Counter()
    for r in ranges:
        s[r.lower] +=1
        s[r.upper] -=1
    start_of_current_interval =None
    intervals_currently_in =0 
    for k in sorted(s.keys()):
        intervals_currently_in += s[k]
        if intervals_currently_in== 0 and start_of_current_interval:
            result.append(Range(start_of_current_interval, k))
            start_of_current_interval=None
        elif start_of_current_interval==None:
            start_of_current_interval= k
    return result


print(join_ranges([Range(2025,2026), Range(2026,2027), Range(2021,2022)]))

def updatea(range:Range, add, value, check, check_value ):

    if add:
        with_change = range.add_op(value)
    else:
        with_change = range.minus_op(value)

    if not check:
        return [with_change]

    

    if check == '<':
        part1 = range.intersection(Range(check_value,float('inf')))
        part2 = with_change.intersection(Range(float('-inf'),check_value))
        return [part1,part2]
    if check == '>':
        part1 = range.intersection(Range(float('-inf'),check_value+1))
        part2 = with_change.intersection(Range(check_value+1,float('inf')))
        return [part1,part2]

def update(ranges, add, value, check, check_value , i):

    rs = []
    for r in ranges:
        rs.extend(r for r in updatea(r, add, value, check, check_value ) if r.size()!= 0)

    return join_ranges(rs)

ranges =[Range(2026,2027)]


for i, l in enumerate(lines[::-1]):
    print(f"{i}:  {l}")
    w = l.split()

    add =w[3] =='+'
    value = int(w[4]) if add else int(w[2])
    check= w[7] if len(w)>6 else None
    check_value = int(w[8]) if len(w)>6 else None


    next_ranges =update(ranges, add, value, check, check_value, i)

        
    ranges = next_ranges
    print(len(ranges))
    print(sum(r.size() for r in ranges))
    


ranges = join_ranges(ranges)

for r in ranges:
    if solve(r.lower, lines)!= 2026:
        raise Exception(f"Error at {r}")

res2 = sum(r.size() for r in ranges)

print(f"result part 2: {res2}")

