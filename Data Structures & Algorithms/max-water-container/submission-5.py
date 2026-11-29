class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        max_water = 0

        front, back = 0, len(heights) - 1
        

        while front < back:
            max_water = max(max_water, (back - front) * min(heights[front], heights[back]))

            if heights[front] < heights[back]:
                front += 1
            else:
                back -= 1
            
        
        return max_water