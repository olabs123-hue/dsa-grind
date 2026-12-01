# ======================================
# LeetCode Problem: minimum path sum
# Language: python3
# Link: https://leetcode.com/problems/minimum-path-sum/
# Synced by: LinkCode
# Date: 12/1/2026, 3:30:20 AM
# ======================================



class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = [float('inf')] * n
        dp[0] = 0

        for i in range(m):
            for j in range(n):
                if j == 0:
                    dp[j] = dp[j] + grid[i][j]
                else:
                    dp[j] = min(dp[j], dp[j - 1]) + grid[i][j]

        return dp[-1]
