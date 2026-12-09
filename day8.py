import math

first = "nbwqgjfk"

def iteration(n):
    return (math.isqrt(8 * n + 1) - 1) // 2

def source_index(k, j):
    return (2 * k - 2) - j

def char_at(p):
    # p is 0-based; hop back until we land inside the seed
    while p >= len(first):
        appended = p - len(first)
        k = iteration(appended) + 1               # the step that wrote p
        block_start = len(first) + (k - 1) * k // 2
        j = p - block_start                       # offset within that step's block
        p = source_index(k, j)
    return first[p]

def password(start, length):
    # start is 1-based, like your brute force (seed[start-1 : ...])
    return "".join(char_at(start - 1 + i) for i in range(length))


print("Part 1:", password(1309, 16))                 # should match your brute-force answer
print("Part 2:",password(1309 + 100000000000000, 16))