class Solution:
    def countPalindromes(self, s, l, r):
        count = 0

        while 0 <= l and r < len(s) and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1

        return count

    def countSubstrings(self, s: str) -> int:
        count = 0
        
        for idx in range(len(s)):
            count += self.countPalindromes(s, idx, idx)
            count += self.countPalindromes(s, idx, idx + 1)
        # for idx, letter in enumerate(s):
        #     radius = 0
        #     center = idx
            
        #     while 0 <= center + radius < len(s) and  (0 <= center - radius < len(s)):
        #         if s[center + radius] == s[center - radius]:
        #             count += 1
        #             radius += 1
        #         else: continue

        #     while 0 <= center + 1 + radius < len(s) and  (0 <= center - radius < len(s)):
        #         if s[center + 1 + radius] == s[center - radius]:
        #             count += 1
        #             radius += 1
        #         else: continue
        return count