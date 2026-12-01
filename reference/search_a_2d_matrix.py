# ======================================
# LeetCode Problem: search a 2d matrix
# Language: python3
# Link: https://leetcode.com/problems/search-a-2d-matrix/
# Synced by: LinkCode
# Date: 12/1/2026, 11:33:32 AM
# ======================================


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1

        while left <= right:
            mid = (left + right) // 2
            value = matrix[mid // n][mid % n]

            if value == target:
                return True
            elif value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False