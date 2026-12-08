class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if not digits:
            return []
        
        keypad = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }


        result = []

        def backtrack(index, current_number):
            if index == len(digits):
                result.append(''.join(current_number))
                return

            for letter in keypad[digits[index]]:

                current_number.append(letter)
                backtrack(index + 1, current_number)
                current_number.pop()

        backtrack(0, [])

        return result

