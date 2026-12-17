class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = {}
        for word in wordDict:
            st = words.setdefault(len(word), set([word]))
            st.add(word)
        
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for idx in range(len(s)):
            if dp[idx]:
                for l in words.keys():
                    if s[idx : idx + l] in words[l]:
                        dp[idx + l] = True
        
        return dp[-1]