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

        dp = [[0] * n for _ in range(2)]
        dp[1][0] = 1
        for i in range(m):
            for j in range(n):
                if obstacleGrid[i][j]:
                    dp[1][j] = 0
                    continue
                
                if j - 1 >= 0:
                    dp[1][j] += dp[1][j - 1]
                if i - 1>= 0:
                    dp[1][j] += dp[0][j]

            dp[0], dp[1] = dp[1], [0] * n
        
        return dp[0][n - 1]
