# ======================================
# LeetCode Problem: distinct subsequences
# Language: python3
# Link: https://leetcode.com/problems/distinct-subsequences/
# Synced by: LinkCode
# Date: 12/3/2026, 9:29:32 AM
# ======================================


class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)

        if m < n:
            return 0

        dp = [0] * (n + 1)
        dp[0] = 1

        for i in range(m):
            for j in range(n, 0, -1):
                if s[i] == t[j - 1]:
                    dp[j] += dp[j - 1]

        return dp[n]