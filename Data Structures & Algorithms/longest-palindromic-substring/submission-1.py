class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        # abcbad
        # abbaaabd

        # O(n^3) , O(n)

        #combined inner loop with string check => O(n^2) O(n)

        # oob for even palindrome on len(s) == 1

        
        # def maxPalindrome(i: int, j: int) -> str:
        #     palindrome = ""

        #     while 0 <= i  and j < len(s) and s[i] == s[j]:
        #         i -= 1
        #         j += 1

        #     return s[i + 1: j]

        
        # palindrome = ""

        # for idx in range(len(s)):
        #     currPalindrome = maxPalindrome(idx, idx)
        #     palindrome = currPalindrome if len(palindrome) < len(currPalindrome) else palindrome

        #     currPalindrome = maxPalindrome(idx, idx + 1)
        #     palindrome = currPalindrome if len(palindrome) < len(currPalindrome) else palindrome


        # return palindrome

        dp = [[False] * len(s) for _ in range(len(s))]
        l, r = 0, 0

        for offset in range (len(s)):
            for i in range(len(s) - offset):
                if offset == 0:
                    dp[i][i + offset] = True
                elif offset == 1:
                    dp[i][i + offset] = s[i] == s[i + offset]
                else:
                    dp[i][i + offset] = dp[i + 1][i + offset - 1] and s[i] == s[i + offset]
                
                if dp[i][i + offset]:
                    l, r = i, i + offset
        
        return s[l : r + 1]