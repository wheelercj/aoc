import sys
from collections import Counter

with open(sys.argv[1]) as file:
    ids: list[int] = [int(line) for line in file]

c: list[int] = [id for id, _ in Counter(ids).most_common()[-3:]]

print(c[0] * c[1] * c[2])
