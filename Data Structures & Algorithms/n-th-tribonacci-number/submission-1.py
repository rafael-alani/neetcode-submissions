class Solution:
    def tribonacci(self, n: int) -> int:
        # recursively look at children until you reach known base cases
        # O(3^n), O(n) space for a dfs

        # if we were to keep partial calculations O(n) O(n)

        # 3. if we only keep the least amount of information necessary to comput the next number O(n) O(1)

        # let's implement 3
        if n < 2: return n

        v1, v2, v3 = 0, 1, 1
        for i in range(3, n + 1):
            v1, v2, v3 = v2, v3, v1 + v2 + v3
        
        return v3
