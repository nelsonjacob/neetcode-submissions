from collections import deque

class Solution:


    WATER = -1
    TREASURE = 0
    LAND = 2147483647
    DIRECTIONS = [(1, 0), (-1, 0), (0, -1), (0, 1)]


    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        if not grid or not grid[0]:
            return

        rows, cols = len(grid), len(grid[0])
        to_visit = deque()

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == self.TREASURE:
                    to_visit.append((row, col))

        
        distance = 1
        while to_visit:

            for _ in range(len(to_visit)):

                row, col = to_visit.popleft()

                for dr, dc in self.DIRECTIONS:

                    new_row = row + dr
                    new_col = col + dc

                    if 0 <= new_row < rows and 0 <= new_col < cols and grid[new_row][new_col] == self.LAND:
                        grid[new_row][new_col] = distance
                        to_visit.append((new_row, new_col))

            distance += 1




        