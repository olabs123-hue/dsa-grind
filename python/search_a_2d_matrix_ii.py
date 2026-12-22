# ======================================
# LeetCode Problem: search a 2d matrix ii
# Language: python3
# Link: https://leetcode.com/problems/search-a-2d-matrix-ii/
# Synced by: LinkCode
# Date: 12/22/2026, 8:20:00 AM
# ======================================


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        row = 0
        col = len(matrix[0]) - 1

        while row < len(matrix) and col >= 0:
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                col -= 1
            else:
                row += 1

        return False