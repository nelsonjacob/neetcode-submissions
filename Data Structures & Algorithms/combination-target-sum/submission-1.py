class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        result = []
        def backtrack(index, path, remaining):

            if remaining == 0:
                result.append(path[:])
                return
            if index == len(nums) or remaining < 0:
                return

    
            path.append(nums[index])
            backtrack(index, path, remaining - nums[index])
            path.pop()
            
            backtrack(index+1, path, remaining)







        backtrack(0, [], target)
        return result
        