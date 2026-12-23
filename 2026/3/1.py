import sys

with open(sys.argv[1]) as file:
    grid = file.read().splitlines()

square_count = 0
size = 1
while size < len(grid):
    y = 0
    while y + size < len(grid):
        x = 0
        while x + size < len(grid):
            if (
                grid[y][x] == "#"
                and grid[y + size][x] == "#"
                and grid[y][x + size] == "#"
                and grid[y + size][x + size] == "#"
            ):
                square_count += 1
            x += 1
        y += 1
    size += 1

print(square_count)
