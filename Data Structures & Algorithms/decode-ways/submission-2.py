from functools import cache
class Solution:
    @cache
    def decodings(self, s, i):
        if i == len(s): return 1
        if i > len(s): return 0

        res = 0
        if 1 <= int(s[i: i+1]) < 10:
            res += self.decodings(s, i+1)
        if i + 1 < len(s) and  10 <= int(s[i: i+2]) <= 26 and s[i] != "0":
            res += self.decodings(s, i+2)
        
        return res

    def numDecodings(self, s: str) -> int:
        # 2^n recursive..
        return self.decodings(s, 0)