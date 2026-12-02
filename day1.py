from collections import Counter
from pathlib import Path

text = Path("data.txt").read_text(encoding="utf-8")
nums = [int(line) for line in text.splitlines()]

top3 = sorted(Counter(nums).items(), key=lambda x: (-x[1]))[:3]
bottom3 = sorted(Counter(nums).items(), key=lambda x: (x[1]))[:3]

top_ans, bottom_ans = 1, 1

for i in range(len(top3)):
    top_ans *= top3[i][0]
    bottom_ans *= bottom3[i][0]

print(f"Top 3: {top_ans} ----- Bottom 3: {bottom_ans}")