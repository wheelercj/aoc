import sys

program = sys.argv[1]

pattern = "roygbv"
i = 0

distance = 0
for waypoint in program:
    i = (i + 1) % len(pattern)
    distance += 1
    while waypoint != pattern[i]:
        i = (i + 1) % len(pattern)
        distance += 1

print(distance)
