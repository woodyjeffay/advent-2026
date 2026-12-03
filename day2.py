from pathlib import Path

STR = "roygbiv"
RANK = {"r": 7, "o": 1, "y": 2, "g": 3, "b": 4, "i": 5, "v": 6}
POS = {c: i for i, c in enumerate(STR)}

text = Path("day2_input.txt").read_text(encoding="utf-8").strip()

# uncomment this line for part 2 of the puzzle
#text = sorted(text, key=RANK.get, reverse=True)

start = POS["r"]
count = 0

for p in map(POS.__getitem__, text):
    answer = p - start
    if answer == 0:
        answer = 6
    elif answer < 0:
        answer += 6
    # print(f"Start Index: {start}-----Destination index: {p}-----Add: {answer}")
    start = p
    count += answer

print(count)


