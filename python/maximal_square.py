# ======================================
# LeetCode Problem: maximal square
# Language: python3
# Link: https://leetcode.com/problems/maximal-square/
# Synced by: LinkCode
# Date: 12/18/2026, 10:54:33 PM
# ======================================


from typing import List

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        rows, cols = len(matrix), len(matrix[0])

        dp = [0] * (cols + 1)
        max_side = 0

        for i in range(1, rows + 1):
            prev = 0

            for j in range(1, cols + 1):
                temp = dp[j]

                if matrix[i - 1][j - 1] == "1":
                    dp[j] = 1 + min(dp[j], dp[j - 1], prev)
                    max_side = max(max_side, dp[j])
                else:
                    dp[j] = 0

                prev = temp

        return max_side * max_side