class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        from collections import Counter

        counts = Counter(nums)
        sorted_counts = dict(sorted(counts.items()))
        keys = list(sorted_counts.keys())
        res = []

        def indexesRespectAvailability(args) -> bool:
            sol_dict = Counter(args)

            for num, needed in sol_dict.items():
                # if sorted_counts[keys[idx]] < v:
                if sorted_counts[num] < needed:
                    return False

            return True

        ## way more edge cases
        ## find the center of the array relative to 0 and move outwards
        # l_idx = -1
        # r_idx = -1
        # for i, key in enumerate(sorted_counts.keys()):
        #     if key <=  0:
        #         l_idx = i
        #     if key >=  0:
        #         r_idx = i
        #         break
        
        # if l_idx == -1 or r_idx == -1:
        #     return []
        # 
        # while not indexesRespectAvailability(l_idx, r_idx):

        # l_idx = 0
        # r_idx = len(keys) - 1
        
        # while l_idx <= r_idx:
        for idx, num1 in enumerate(keys):
            for idx2 in range(idx, len(keys)):
                num2 = keys[idx2]

                num3 = - (num1 + num2)
                triple = (num1, num2, num3)

                if sorted_counts.get(num3) is not None and indexesRespectAvailability(triple) and num2 <= num3:
                    res.append(triple)

        return res
            