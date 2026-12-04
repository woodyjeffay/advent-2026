"""
vectorised solution to part 2 takes ~0.08s to run
part 2 solution using loops takes ~4.66s
"""

from pathlib import Path
import time
import numpy as np

lines = Path("day3_input.txt").read_text(encoding="utf-8").splitlines()
text = np.array([list(line) for line in lines])
n_rows, n_cols = text.shape

def straight(lines, text, count, n_rows, n_cols):
    """ solution to part 1 """
    for (row, col), char in np.ndenumerate(text):
        for i in range(1, np.maximum(n_rows, n_cols)):
            r, c = row + i, col + i
            if r >= n_rows or c >= n_cols:
                break
            if text[row, col] == "#":
                if text[row + i, col + i] == text[row, col] and text[row + i, col] == text[row, col] and text[row, col + i] == text[row, col]:
                    count += 1  
    return count


count = 0
print(straight(lines, text, count, n_rows, n_cols))


def wonky(lines, text, count_1, n_rows, n_cols):
    """ improved approach to part 2 """
    # makes a grid of Trues where there are hashes, Falses on dots
    grid = text == "#"
    # gives list of indexes of hashes
    hashes = np.argwhere(grid)
    for p1 in hashes:
        # creates an array of all vectors from starting to # to other hashes 
        vector = hashes - p1
        # rotates each vector 90 degrees: [row, col] -> [col, -row]
        rotated_vector = np.column_stack((vector[:, 1], -vector[:, 0]))
        # find 3rd, 4th corner
        p3 = p1 + rotated_vector
        p4 = hashes + rotated_vector
        # check p1 != p2 and that p3, p4 are inside the grid
        ok = ((vector != 0).any(axis=1) & (p3[:, 0] >= 0) & (p3[:, 0] < n_rows) & (p3[:, 1] >= 0) & (p3[:, 1] < n_cols) & (p4[:, 0] >= 0) & (p4[:, 0] < n_rows) & (p4[:, 1] >= 0) & (p4[:, 1] < n_cols))
        # keep only rows where above is True: p1, p2 don't nede checking since they came from hashes - they are definitely #s and are definitely in the grid
        p3, p4 = p3[ok], p4[ok]
        # looks up each p3, p4 in the grid and gives True only where both are #
        # count_nonzero counts Trues as 1s      
        count_1 += np.count_nonzero(grid[p3[:, 0], p3[:, 1]] & grid[p4[:, 0], p4[:, 1]])
    # the other #s find the same square again, starting from a different p1, so divide by 4 for the answer
    return count_1 / 4


count_1 = 0
start = time.perf_counter()
print(wonky(lines, text, count_1, n_rows, n_cols))
print(f"wonky took {time.perf_counter() - start:.2f}s")


def loops(text, n_rows, n_cols, count_2):
    """ my original, slow, approach to part 2 """
    # take a point
    for row in range(n_rows):
        for col in range(n_cols):
            if text[row, col] != "#":
                continue
            # loop until we get the next hash
            for row2 in range(n_rows):
                for col2 in range(n_cols):
                    if text[row2, col2] != "#":
                        continue
                    if row2 == row and col2 == col:
                        continue
                    # vector = p2 - p1 = (v1, v2)
                    v1 = row2 - row
                    v2 = col2 - col
                    # turn the vector 90 degrees: (v1, v2) -> (v2, -v1)
                    # p3 = p1 + (v2, -v1)
                    row3 = row + v2
                    col3 = col - v1
                    # p4 = p2 + (v2, -v1)
                    row4 = row2 + v2
                    col4 = col2 - v1
                    # skip points outside the grid
                    if row3 < 0 or row3 >= n_rows or col3 < 0 or col3 >= n_cols:
                        continue
                    if row4 < 0 or row4 >= n_rows or col4 < 0 or col4 >= n_cols:
                        continue
                    # if p3, p4 are #, count += 1
                    if text[row3, col3] == "#" and text[row4, col4] == "#":
                        count_2 += 1
    # each square gets found once from each of its 4 sides
    return count_2 // 4


count_2 = 0
start_2 = time.perf_counter()
print(loops(text, n_rows, n_cols, count_2))
print(f"loops took {time.perf_counter() - start_2:.2f}s")