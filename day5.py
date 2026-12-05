import itertools
from collections import deque
import numpy as np

LIMIT = 9999


def append_one(n: int, A="1") -> int:
    """[A]: When pressed, appends A to the displayed value. (If the displayed value was 0,
    it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once
    would change the value to 3, and pushing it a second time would change the value to 33.
    """
    arr = [i for i in str(n)]
    arr.append(A)
    result = int("".join(map(str, arr)))
    return result


def append_six(n: int, A="6") -> int:
    arr = [i for i in str(n)]
    arr.append(A)
    result = int("".join(map(str, arr)))
    return result


def one_to_nine(n: int, a="1", b="9") -> int:
    """[A->B]: When pressed, replaces all instances of A in the displayed value with B.
    If the screen currently shows 101, pushing [1->8] would change the value to 808.
    If the screen currently shows 0, pushing [0->8] would change the value to 8.
    """
    return int(str(n).replace(a, b))


def zero_to_seven(n: int, a="0", b="7") -> int:
    """[A->B]: When pressed, replaces all instances of A in the displayed value with B.
    If the screen currently shows 101, pushing [1->8] would change the value to 808.
    If the screen currently shows 0, pushing [0->8] would change the value to 8.
    """
    return int(str(n).replace(a, b))


def multiply_by_six(n: int, value=6) -> int:
    """[*A]: When pressed, multiplies the displayed value by A. If the screen currently
    shows 0, pushing [*11] once would leave the value as 0; if the screen currently
    shows 123, pushing [*11] would change the value to 1353.
    """
    return n * value


def multiply_by_seven(n: int, value=7) -> int:
    """[*A]: When pressed, multiplies the displayed value by A. If the screen currently
    shows 0, pushing [*11] once would leave the value as 0; if the screen currently
    shows 123, pushing [*11] would change the value to 1353.
    """
    return n * value


def divide(n: int, value=3) -> int:
    """[/A]: When pressed, divides the displayed value by A, rounded down. If the screen
    currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again
    would change the value to 2.
    """
    return n // value


def backspace(n: int) -> int:
    return n // 10


def octal(n: int) -> int:
    """[oct]: When pressed, replaces the displayed value with the digits of its octal
    representation. If the screen currently shows 123, pushing [oct] would change the
    value to 173; pushing [oct] a second time would change the value to 255.
    """
    octal = oct(n)[2:]
    return int(octal)


def nothing(n: int) -> int:
    return n


funcs = [
    append_one,
    append_six,
    one_to_nine,
    zero_to_seven,
    multiply_by_six,
    multiply_by_seven,
    divide,
    backspace,
    octal,
    nothing,
]


def call_funcs(funcs):
    # values = np.array([], dtype=int)
    values = {0}
    array = np.array([p for p in itertools.product(funcs, repeat=3)])

    for i in array:
        n = 0
        for func in (i[2], i[1], i[0]):
            n = func(n)
            values.add(n)
    # values = np.array(sorted(Counter(values)))
    return sum(values)


def reachable(funcs):
    start = 0
    seen = {start}
    q = deque([start])

    while q:
        n = q.popleft()
        for func in funcs:
            m = func(n)
            if m > LIMIT:
                continue
            if m not in seen:
                seen.add(m)
                q.append(m)
    return sorted(seen)


if __name__ == "__main__":
    print(f"Part 1: {call_funcs(funcs)}")
    print(f"Part 2: {sum(reachable(funcs))}")
