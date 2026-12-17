class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
    #[0,0,0,0],
    #[0,0,1,0],
    #[0,0,0,0],
    #[0,0,0,0],
    #[0,1,0,0]

    # 1. solving for rectangles of 0s 4! (4, 2) => D D D R => (4 + 1)! / (4! * 1!) =5
    # res[1, 1] = res[1, 0] + res[0, 1], doing this recursively get to res[m -1, n -1]
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        for i in range(m):
            for j in range(n):
                if obstacleGrid[i][j]:
                    dp[i][j] = 0
                    continue
                
                if j - 1 >= 0:
                    dp[i][j] += dp[i][j - 1]
                if i - 1 >= 0:
                    dp[i][j] += dp[i - 1][j]

        
        return dp[m - 1][n - 1]
