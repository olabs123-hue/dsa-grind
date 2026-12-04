# ======================================
# LeetCode Problem: palindrome partitioning
# Language: python3
# Link: https://leetcode.com/problems/palindrome-partitioning/
# Synced by: LinkCode
# Date: 12/4/2026, 12:39:58 PM
# ======================================


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        result = []
        path = []

        dp = [[False] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 1 or dp[i + 1][j - 1]):
                    dp[i][j] = True

        def backtrack(start):
            if start == n:
                result.append(path[:])
                return

            for end in range(start, n):
                if dp[start][end]:
                    path.append(s[start:end + 1])
                    backtrack(end + 1)
                    path.pop()

        backtrack(0)
        return result