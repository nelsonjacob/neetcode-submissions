from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        if not grid or not grid[0]:
            return

        rows, cols = len(grid), len(grid[0])

        WATER = -1
        TREASURE = 0
        LAND = 2147483647



        
        to_visit = deque()



        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == TREASURE:
                    to_visit.append((row, col))

        
        distance = 1
        while to_visit:

            for _ in range(len(to_visit)):

                row, col = to_visit.popleft()

                for r, c in [(1,0), (-1, 0), (0,-1), (0,1)]:

                    new_row = row + r
                    new_col = col + c

                    if new_row >= 0 and new_row < rows and new_col >= 0 and new_col < cols and grid[new_row][new_col] == LAND:
                        grid[new_row][new_col] = distance
                        to_visit.append((new_row, new_col))

            distance += 1
        
        return




        