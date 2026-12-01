# ======================================
# LeetCode Problem: unique paths
# Language: python3
# Link: https://leetcode.com/problems/unique-paths/
# Synced by: LinkCode
# Date: 12/1/2026, 3:29:27 AM
# ======================================



class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n

        for i in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]

        return dp[-1]
