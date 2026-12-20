import sys
from collections import Counter


def main():
    program = sys.argv[1]

    counts = Counter(program)
    unique = set(program)

    rearranged = ""
    total_dist = 0
    prev = "r"
    while unique:
        furthest, dist = get_furthest(prev, unique)
        total_dist += dist + ((counts[furthest] - 1) * 6)
        prev = furthest
        unique.remove(furthest)
        rearranged += furthest * counts[furthest]

    print(rearranged)
    print(total_dist)


def get_furthest(prev: str, unique: set[str]) -> tuple[str, int]:
    pattern = "roygbv"
    i = (pattern.index(prev) + 1) % len(pattern)

    furthest_dist = 1
    furthest_i = i
    dist = 1
    while pattern[i] != prev:
        if pattern[i] in unique:
            furthest_i = i
            furthest_dist = dist
        i = (i + 1) % len(pattern)
        dist += 1

    if pattern[i] in unique:
        furthest_i = i
        furthest_dist = dist

    return (pattern[furthest_i], furthest_dist)


main()
