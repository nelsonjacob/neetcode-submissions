class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:



        def get_match_binary_search(match, start_i):

            low, high = start_i, len(numbers) - 1


            while low <= high:
                mid = low + (high - low) // 2

                if numbers[mid] == match:
                    return mid
                elif numbers[mid] < match:
                    low = mid + 1
                else:
                    high = mid - 1

            return None


        for i, num in enumerate(numbers):

            match = target - num
            

            if match >= num:

                result = get_match_binary_search(match, i+1)
                
                if result:
                    return [i+1, result+1]

        return []
        