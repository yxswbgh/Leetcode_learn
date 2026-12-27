from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()
        return nums[-k]


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        array = []
        for num in nums:
            array.append(num)
            if len(array)>k:
                array.remove(min(array))

        return min(array)

import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        array = []
        for num in nums:
            heapq.heappush(array,num)
            if len(array)>k:
                heapq.heappop(array)

        return array[0]















