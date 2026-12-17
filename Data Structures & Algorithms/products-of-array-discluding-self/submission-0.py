class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref, suf, res = [], [], []
        
        currPref, currSuf = 1, 1
        for idx, num in enumerate(nums):
            pref.append(currPref)
            currPref *= num
        
        for idx, num in enumerate(reversed(nums)):
            suf.append(currSuf)
            currSuf *= num
        suf.reverse()

        for p, s in zip(pref, suf):
            res.append(p * s)
        
        return res
    
    
