# ======================================
# LeetCode Problem: longest increasing path in a matrix
# Language: python3
# Link: https://leetcode.com/problems/longest-increasing-path-in-a-matrix/
# Synced by: LinkCode
# Date: 12/31/2026, 4:31:14 PM
# ======================================


from typing import List
from functools import lru_cache

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        rows, cols = len(matrix), len(matrix[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        @lru_cache(None)
        def dfs(r, c):
            longest = 1

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    matrix[nr][nc] > matrix[r][c]):

                    longest = max(longest, 1 + dfs(nr, nc))

            return longest

        return max(dfs(r, c)
                   for r in range(rows)
                   for c in range(cols))