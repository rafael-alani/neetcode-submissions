from functools import cache

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        @cache
        def recursive(idx1, idx2):
            nonlocal text1, text2
            if idx1 == len(text1) or idx2 == len(text2): return 0

            if text1[idx1] == text2[idx2]:
                return 1 + recursive(idx1 + 1, idx2 + 1)
            else:
                return max(recursive(idx1 + 1, idx2), recursive(idx1, idx2 + 1))
        
        return recursive(0, 0)