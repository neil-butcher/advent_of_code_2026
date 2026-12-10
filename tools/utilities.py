import re
import sys

def extract_integers(text: str) -> list[int]:
    return [int(x) for x in re.findall(r'-?\d+', text)]

def int_lists(strings: list[str]) -> list[list[int]]:
    return [
        extract_integers(s)
        for s in strings
    ]


udlr = [(0,1), (0,-1), (-1,0), (1,0)]
import math
from functools import reduce
