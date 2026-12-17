class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # hasmap of counts -> 2 -> reset
        substring_letters = set()
        l, r = 0, 0
        max_sub= 0
        while r < len(s):
            if s[r] not in substring_letters:
                substring_letters.add(s[r])
            else:
                max_sub = max(max_sub, len(substring_letters))

                while s[l] != s[r]:
                    substring_letters.remove(s[l])
                    l += 1
                l += 1

            r += 1
        
        return max(max_sub, len(substring_letters))