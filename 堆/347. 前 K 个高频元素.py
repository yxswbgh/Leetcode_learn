
from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c=Counter(nums) # {1:6,2:8,18:3...}
        heap=[]
        for num,freq in c.items():
            heapq.heappush(heap,(freq,num))
            if len(heap)>k:
                heapq.heappop(heap)

        return [num for _,num in heap]
