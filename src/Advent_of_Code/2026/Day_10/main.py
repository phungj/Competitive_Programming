from collections import deque
from math import prod

def parse_input(data):
    regions = []

    for block in data.strip().split("\n\n"):
        grid = block.splitlines()

        robots = []
        shelters = []

        for r, row in enumerate(grid):
            for c, tile in enumerate(row):
                if tile == "@":
                    robots.append((r, c))
                elif tile == "S":
                    shelters.append((r, c))

        regions.append({
            "grid": grid,
            "robots": robots,
            "shelters": shelters,
        })

    return regions

def bfs(grid, start):
    rows = len(grid)
    cols = len(grid[0])

    neighbors = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    ]

    visited = {start}
    queue = deque([(start, 0)])

    while queue:
        (r, c), distance = queue.popleft()

        if grid[r][c] == "S":
            return distance

        for dr, dc in neighbors:
            nr, nc = r + dr, c + dc
            neighbor = (nr, nc)

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            if grid[nr][nc] == "#":
                continue

            if neighbor in visited:
                continue

            visited.add(neighbor)
            queue.append((neighbor, distance + 1))

    return -1  # No reachable shelter

def solve_region(grid):
    total = 0

    for r, row in enumerate(grid):
        for c, tile in enumerate(row):
            if tile == "@":
                total += bfs(grid, (r, c))

    return total

regions = None

with open("input.txt", "r") as file:
    regions = parse_input(file.read())

minimum_sums = []

for region in regions:
    region_sum = 0

    for robot in region['robots']:
        region_sum += bfs(region['grid'], robot)

    minimum_sums.append(region_sum)

print(prod(minimum_sums))