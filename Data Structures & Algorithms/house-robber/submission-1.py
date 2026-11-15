class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) < 3:
            return max(nums)

        prev_house = nums[0]
        curr_house = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            new_max = max(curr_house, nums[i] + prev_house)

            prev_house = curr_house
            curr_house = new_max

        
        return curr_house
        