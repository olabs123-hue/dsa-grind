# ======================================
# LeetCode Problem: spiral matrix ii
# Language: python3
# Link: https://leetcode.com/problems/spiral-matrix-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 3:27:57 AM
# ======================================



class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        matrix = [[0] * n for _ in range(n)]

        left, right = 0, n - 1
        top, bottom = 0, n - 1
        num = 1

        while left <= right and top <= bottom:

            # Left to right
            for col in range(left, right + 1):
                matrix[top][col] = num
                num += 1
            top += 1

            # Top to bottom
            for row in range(top, bottom + 1):
                matrix[row][right] = num
                num += 1
            right -= 1

            # Right to left
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    matrix[bottom][col] = num
                    num += 1
                bottom -= 1

            # Bottom to top
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    matrix[row][left] = num
                    num += 1
                left += 1

        return matrix
