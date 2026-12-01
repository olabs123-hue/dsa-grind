# ======================================
# LeetCode Problem: unique paths ii
# Language: python3
# Link: https://leetcode.com/problems/unique-paths-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 3:29:51 AM
# ======================================



class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        dp = [0] * n
        dp[0] = 1

        for i in range(m):
            for j in range(n):
                if obstacleGrid[i][j] == 1:
                    dp[j] = 0
                elif j > 0:
                    dp[j] += dp[j - 1]

        return dp[-1]
