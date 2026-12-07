from collections import deque
from pathlib import Path

# ---------- Parse the wiring manual into an undirected graph ----------

graph = {}

text = Path("day6_input.txt").read_text(encoding="utf-8").strip().splitlines()
for line in text:
    left, right = line.split("-")
    left = int(left)
    right = [int(n) for n in right.split(",")]
    if left not in graph:
        graph[left] = []
    for n in right:
        if n not in graph:
            graph[n] = []
        graph[left].append(n)
        graph[n].append(left)


def bfs_distances(graph, start):
    """Hop count from start to every other light."""
    dist = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in dist:
                dist[neighbour] = dist[node] + 1
                queue.append(neighbour)
    return dist


# ---------- Part 1: the light in the middle of the grid ----------

# worst case for each key = its furthest distance to any other node;
# the middle light is the one whose worst case is smallest
worst_case = {node: max(bfs_distances(graph, node).values()) for node in graph}
best = min(worst_case, key=worst_case.get)
print(f"Part 1: {best} with worst case {worst_case[best]}")


# ---------- Part 2: coordinates of light 2026 ----------

# The grid is 41 x 41 with no gaps, so hop count == Manhattan distance.
# Each (position, hops) pair says the target lies on a diamond around that position.


def locate(points):
    """Return every grid point exactly `hops` away (Manhattan) from each ((x, y), hops)."""
    (x0, y0), d0 = points[0]
    # walk the edge of the first diamond, keep the points that fit all the others
    edge = {(x0 + dx, y0 + s * (d0 - abs(dx))) for dx in range(-d0, d0 + 1) for s in (1, -1)}
    return sorted(
        (x, y) for x, y in edge
        if all(abs(x - px) + abs(y - py) == d for (px, py), d in points[1:])
    )


coords = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

TARGET = 2026
hops = {light: bfs_distances(graph, light)[TARGET] for light in coords}  # 26, 21, 30
print(hops)

# The three given lights only narrow it down to a line (x - y = -9),
# so add a fourth data point: corner light 1347 sits at (20, 26).
# (Found the same way: lights with 2 neighbours are the corners
corner, corner_xy = 1347, (20, 26)

points = [(coords[light], hops[light]) for light in coords]
points.append((corner_xy, bfs_distances(graph, corner)[TARGET]))  # 29

print(f"Part 2: {locate(points)}")
