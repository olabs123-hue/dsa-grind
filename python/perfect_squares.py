# ======================================
# LeetCode Problem: perfect squares
# Language: python3
# Link: https://leetcode.com/problems/perfect-squares/
# Synced by: LinkCode
# Date: 12/23/2026, 8:57:19 AM
# ======================================


class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [float('inf')] * n

        for i in range(1, n + 1):
            j = 1

            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1

        return dp[n]