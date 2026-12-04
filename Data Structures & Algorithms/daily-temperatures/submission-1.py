class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        result = [0] * len(temperatures)
        stack = [] #temp on day, index of day


        for i, temp in enumerate(temperatures):

            while stack and stack[-1][0] < temp:

                temp_i, day_i = stack.pop()

                result[day_i] = i - day_i

            stack.append((temp, i))

        return result