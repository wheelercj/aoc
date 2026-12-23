import sys
from collections import namedtuple

with open(sys.argv[1]) as file:
    grid = file.read().splitlines()

Point = namedtuple("Point", ["x", "y"])

trees: list[Point] = []
for y, line in enumerate(grid):
    for x, cell in enumerate(line):
        if cell == "#":
            trees.append(Point(x, y))


def is_tree(point: Point) -> bool:
    return 0 <= point.x < len(grid) and 0 <= point.y < len(grid) and grid[point.y][point.x] == "#"


squares: set[tuple[tuple[int, int], ...]] = set()
while trees:
    tree1 = trees.pop()
    for tree2 in trees:
        dy = tree2.y - tree1.y
        dx = tree2.x - tree1.x

        point3 = Point(tree2.x - dy, tree2.y + dx)
        if is_tree(point3):
            point4 = Point(point3.x - dx, point3.y - dy)
            if is_tree(point4):
                squares.add(tuple(sorted((tree1, tree2, point3, point4))))

        point3 = Point(tree2.x + dy, tree2.y - dx)
        if is_tree(point3):
            point4 = Point(point3.x - dx, point3.y - dy)
            if is_tree(point4):
                squares.add(tuple(sorted((tree1, tree2, point3, point4))))

print(len(squares))
