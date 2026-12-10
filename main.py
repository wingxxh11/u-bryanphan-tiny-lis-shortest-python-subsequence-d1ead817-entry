import os
from bisect import bisect_left

name = os.listdir("/input")[0]
numbers = map(int, open("/input/" + name).read().split())
answers = []
for _ in range(next(numbers)):
    tails = []
    for _ in range(next(numbers)):
        value = next(numbers)
        place = bisect_left(tails, value)
        tails[place:place + 1] = [value]
    answers.append(len(tails))
open("/output/" + name[:-2] + "out", "w").write("\n".join(map(str, answers)))
