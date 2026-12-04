import numpy as np
from pathlib import Path
text = Path("day4_input.txt").read_text(encoding="utf-8").strip("\n")

part1_input = [line for line in text.splitlines()]
part2_input= ''.join(text.splitlines())

def x_match(a, b : str) -> bool:
    # convert a, b to numpy array
    a = np.array([i for i in a])
    b = np.array([i for i in b])
    # get the max length of the two
    length = np.maximum(len(a), len(b))
    # pad shorter one with ?s to account for clipped chunks
    b = np.pad(b, (0, length - len(b)), "constant", constant_values="?")

    for i in range(length):
        if a[i] == b[i] or a[i] == "?" or b[i] == "?":
            pass
        else:
            return False
    return True

def y_match(a, b: str) -> bool:
    for x, y in zip(a, b):
        if x != y and x != "?" and y != "?":
            return False
    return True


def chunk(line: str) -> int:
    for idx in range(len((line))):
        chunk_size = idx + 1
        temp_chunk = list(line[:chunk_size])

        for start in range(chunk_size, len(line), chunk_size):
            chunk = line[start: start + chunk_size]
            if not y_match(temp_chunk, chunk):
                break
            for j, c in enumerate(chunk):
                if temp_chunk[j] == "?":
                    temp_chunk[j] = c
        else:
            return chunk_size
    return 0


count = 0
for line in part1_input:
    count += chunk(line) 

part2 = chunk(part2_input)

print(f"Part 1: {count} ---- Part 2: {part2}")

