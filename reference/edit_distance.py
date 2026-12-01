# ======================================
# LeetCode Problem: edit distance
# Language: python3
# Link: https://leetcode.com/problems/edit-distance/
# Synced by: LinkCode
# Date: 12/1/2026, 11:32:38 AM
# ======================================


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        # dp[i][j] = min operations to turn word1[:i] into word2[:j]
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m + 1):
            dp[i][0] = i          # delete all i characters
        for j in range(n + 1):
            dp[0][j] = j          # insert all j characters

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]       # characters match: no cost
                else:
                    dp[i][j] = 1 + min(
                        dp[i - 1][j],      # delete from word1
                        dp[i][j - 1],      # insert into word1
                        dp[i - 1][j - 1],  # replace
                    )

        return dp[m][n]