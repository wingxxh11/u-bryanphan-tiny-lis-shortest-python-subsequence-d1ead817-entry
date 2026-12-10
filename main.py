import os
from bisect import bisect_left

name = os.listdir('/input')[0]
data = map(int, open('/input/' + name).read().split())
answers = []
for _ in range(next(data)):
    tails = []
    for _ in range(next(data)):
        x = next(data)
        j = bisect_left(tails, x)
        tails[j:j + 1] = x,
    answers.append(str(len(tails)))
open('/output/' + name[:-2] + 'out', 'w').write('\n'.join(answers))
