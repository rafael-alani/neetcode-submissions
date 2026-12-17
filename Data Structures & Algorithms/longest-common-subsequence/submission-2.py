from functools import cache

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        # @cache
        cache = [[None] * (len(text2) + 1 )for _ in range(len(text1) + 1)]
        def recursive(idx1, idx2):
            # nonlocal text1, text2
            if idx1 == len(text1) or idx2 == len(text2):
                return 0
            if cache[idx1][idx2] is not None:
                return cache[idx1][idx2]

            res = 0
            if text1[idx1] == text2[idx2]:
                res = 1 + recursive(idx1 + 1, idx2 + 1)
                # res = cache[idx1 + 1][idx2 + 1] + 1 if cache[idx1 + 1][idx2 + 1] is not None else 1 + recursive(idx1 + 1, idx2 + 1)
                # return res
            else:
                # res1 = cache[idx1 + 1][idx2]  if cache[idx1 + 1][idx2] is not None else recursive(idx1 + 1, idx2)
                # res2 = cache[idx1][idx2 + 1] if cache[idx1][idx2 + 1] is not None else recursive(idx1, idx2 + 1)
                # return max(res1, res2)
                res =  max(recursive(idx1 + 1, idx2), recursive(idx1, idx2 + 1))
            
            cache[idx1][idx2] = res
            return res
        
        return recursive(0, 0)