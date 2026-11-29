
import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        
        frequencies = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, count in frequencies.items():
            buckets[count].append(num)


        result = []

        for count in range(len(nums), 0, -1):
            for num in buckets[count]:
                result.append(num)

                if len(result) == k:
                    return result  
            
        return result
