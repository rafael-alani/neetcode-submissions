from math import floor

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(c.lower() for c in s if c.isalnum())
        i = 0; j = len(s) - 1

        for _ in range(floor(len(s) / 2)):
            if s[i] != s[j]:
                return False
            
            i += 1
            j -= 1
        
        return True