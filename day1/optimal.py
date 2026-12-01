from collections import Counter
from heapq import nlargest,nsmallest
from math import prod

with open("input.txt") as f:
    nums = list(map(int, f.read().splitlines()))

# heapq goated, since only top 3 and bottom 3 needed we can easily find it all in basically linear time
# Uses heapq.nlargest
def largest3():
    frequency = Counter(nums)
    top3 = nlargest(3, frequency, key=frequency.get)
    return prod(top3)

# Uses heapq.nlargest
def smallest3():
    frequency = Counter(nums)
    bottom3 = nsmallest(3, frequency, key=frequency.get)
    return prod(bottom3)

part1ans = largest3()
part2ans = smallest3()

print(part1ans,"\n",part2ans)