import os
from bisect import bisect_left

# Patience-sorting LIS length per case: tails[k] is the smallest
# possible tail of an increasing subsequence of length k+1 so far.
name = os.listdir('/input')[0]
nums = map(int, open('/input/' + name).read().split())
answers = []
for _ in range(next(nums)):
    tails = []
    for _ in range(next(nums)):
        x = next(nums)
        j = bisect_left(tails, x)
        tails[j:j + 1] = [x]
    answers.append(len(tails))
open('/output/' + name[:-3] + '.out', 'w').write('\n'.join(map(str, answers)))
