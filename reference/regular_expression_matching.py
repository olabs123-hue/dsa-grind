# ======================================
# LeetCode Problem: regular expression matching
# Language: python3
# Link: https://leetcode.com/problems/regular-expression-matching/
# Synced by: LinkCode
# Date: 11/30/2026, 8:43:27 PM
# ======================================


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)

        # dp[i][j] = does s[:i] match p[:j]?
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        # Patterns like a*, a*b*, a*b*c* can match the empty string
        for j in range(2, n + 1):
            if p[j - 1] == '*':
                dp[0][j] = dp[0][j - 2]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if p[j - 1] == '*':
                    # Zero occurrences of the preceding element
                    dp[i][j] = dp[i][j - 2]
                    # One or more occurrences, if the preceding element matches s[i-1]
                    if p[j - 2] == '.' or p[j - 2] == s[i - 1]:
                        dp[i][j] = dp[i][j] or dp[i - 1][j]
                else:
                    if p[j - 1] == '.' or p[j - 1] == s[i - 1]:
                        dp[i][j] = dp[i - 1][j - 1]

        return dp[m][n]