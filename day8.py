import math

seed = "nbwqgjfk"

def step_number(n):
    # What it does:
    #   n = how many chars past the end of the seed we are (0 = first appended char).
    #   Returns how many steps were fully finished before that char.
    #   char_at adds 1 to get the step the char belongs to.
    #
    # How we got the formula:
    #   Step 1 adds 1 char, step 2 adds 2, step 3 adds 3, ...
    #   So after m steps the total added is 1 + 2 + ... + m = m(m+1)/2.
    #   We want the biggest m where that total is still <= n:
    #     m(m+1)/2 <= n   ->   m^2 + m - 2n <= 0
    # implies...
    return (-1 + math.isqrt(8 * n + 1)) // 2

def source_index(k, j):
    # index that the j-th char of step k's block was copied from
    # (the block is indices k-1..2k-2 in reverse order)
    return (2 * k - 2) - j

def char_at(p):
    # step backwards until we land inside the seed
    # figure out index from seed an index was copied from 
    while p >= len(seed):
        appended = p - len(seed)
        k = step_number(appended) + 1
        block_start = len(seed) + (k - 1) * k // 2
        # j says how far into the copied block the character is
        j = p - block_start
        # retuns the original index from seed 
        p = source_index(k, j)
    return seed[p]

def password(start, length):
    # gets characters from starting position until length of password
    return "".join(char_at(start - 1 + i) for i in range(length))


print("Part 1:", password(1309, 16))                 # should match your brute-force answer
print("Part 2:",password(1309 + 100000000000000, 16))