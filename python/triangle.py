# ======================================
# LeetCode Problem: triangle
# Language: python3
# Link: https://leetcode.com/problems/triangle/
# Synced by: LinkCode
# Date: 12/4/2026, 12:43:14 AM
# ======================================


class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        dp = triangle[-1][:]

        for i in range(len(triangle) - 2, -1, -1):
            for j in range(len(triangle[i])):
                dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])

        return dp[0]