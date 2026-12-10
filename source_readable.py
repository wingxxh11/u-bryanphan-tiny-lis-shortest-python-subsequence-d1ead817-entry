import os
from bisect import bisect_left

# Readable source for main.py (the golfed entrypoint).
# Patience sorting: tails[k] is the smallest possible tail value of
# an increasing subsequence of length k+1 seen so far; the LIS
# length of a case is len(tails) after its last element.
name = os.listdir('/input')[0]
nums = map(int, open('/input/' + name).read().split())
answers = []
for _ in range(next(nums)):
    tails = []
    for _ in range(next(nums)):
        # Slice-assign unifies append (j == len) and replace (j < len).
        j = bisect_left(tails, x := next(nums))
        tails[j:j + 1] = [x]
    answers.append(len(tails))
open('/output/' + name[:-3] + '.out', 'w').write('\n'.join(map(str, answers)))
