class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:


        FILL_CHAR = '!'

        rows, cols = len(board), len(board[0])

        def backtrack(index, row, col):
            # We want to check word[row][col] against word[row][col], then do DFS from this point on the four corners
            if index == len(word):
                return True

            if row < 0 or row >= rows or col < 0 or col >= cols or word[index] != board[row][col]:
                return False


            temp_char = board[row][col]
            board[row][col] = FILL_CHAR
            
            result = (backtrack(index+1, row+1, col)
                    or backtrack(index+1, row-1, col)
                    or backtrack(index+1, row, col+1)
                    or backtrack(index+1, row, col-1))
            

            board[row][col] = temp_char
            return result
            

            
            
            
    


        for row in range(rows):
            for col in range(cols):
                if backtrack(0, row, col):
                    return True
        
        return False
        