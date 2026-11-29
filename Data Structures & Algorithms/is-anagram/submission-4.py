class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_counts = [0] * 26

        for s_char in s:
            s_counts[ord(s_char) - ord('a')] += 1

        for t_char in t:

            t_index = ord(t_char) - ord('a') 
            if s_counts[t_index] <= 0:
                return False
            
            s_counts[t_index] -= 1
        
        return True
