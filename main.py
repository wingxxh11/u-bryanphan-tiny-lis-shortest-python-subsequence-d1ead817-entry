import os
from bisect import bisect_left

name = os.listdir("/input")[0]
data = open("/input/" + name).read().split()
values = iter(map(int, data))
cases = next(values)
answers = []
for _ in range(cases):
    count = next(values)
    tails = []
    for _ in range(count):
        value = next(values)
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    answers.append(str(len(tails)))
out = open("/output/" + name[:-2] + "out", "w")
out.write("\n".join(answers))
