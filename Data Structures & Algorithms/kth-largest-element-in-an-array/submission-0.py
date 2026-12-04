
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        

        max_k_arr = []

        heapq.heapify(max_k_arr)

        for i, num in enumerate(nums):

            if i < k:
                heapq.heappush(max_k_arr, num)
                continue

            # max_k_arr has k elements

            if num > max_k_arr[0]:
                heapq.heappop(max_k_arr)
                heapq.heappush(max_k_arr, num)

        
        return max_k_arr[0]

