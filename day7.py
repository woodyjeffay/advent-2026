"""
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B

You can find the SHOVEL by following the instructions as necessary:

    SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
    C is -91,+60 from D, but the location of D is unknown.
    D is between E (at 10379,13888) and B (unknown).
    B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
    Now that B and E are known, D must be exactly halfway between them at 10501,13717.
    That means C must be at 10410,13777 (-91,+60 from D).
    Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.
"""
import numpy as np
from pathlib import Path

lines = Path(__file__).with_name("day7_input.txt").read_text().strip().splitlines()


def parse_xy(text):
    x, y = text.split(",")
    return [int(x), int(y)]


# Every line is a linear equation: a weighted sum of positions equals a constant.
#   "A is at x,y"          ->  A          = (x, y)
#   "A is +dx,+dy from B"  ->  A - B      = (dx, dy)
#   "A is between B and C" ->  2A - B - C = (0, 0)
equations = []
for line in lines:
    if " is at " in line:
        name, xy = line.split(" is at ")
        equations.append(([(name, 1)], parse_xy(xy)))
    elif " is between " in line:
        name, rest = line.split(" is between ")
        a, b = rest.split(" and ")
        equations.append(([(name, 2), (a, -1), (b, -1)], [0, 0]))
    else:
        name, rest = line.split(" is ")
        offset, ref = rest.split(" from ")
        equations.append(([(name, 1), (ref, -1)], parse_xy(offset)))

# Some names are defined twice and some only appear on the right-hand side,
# so instead of resolving them one by one, solve the whole system at once.
names = sorted({name for terms, _ in equations for name, _ in terms})
column = {name: i for i, name in enumerate(names)}

A = np.zeros((len(equations), len(names)))
B = np.array([rhs for _, rhs in equations])
for row, (terms, _) in enumerate(equations):
    for name, weight in terms:
        A[row, column[name]] += weight

solution, *_ = np.linalg.lstsq(A, B, rcond=None)


def position(name):
    x, y = solution[column[name]]
    return round(x), round(y)


print("SHOVEL:", position("SHOVEL"))
print("X:", position("X"))
