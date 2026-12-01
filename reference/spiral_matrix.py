# ======================================
# LeetCode Problem: spiral matrix
# Language: python3
# Link: https://leetcode.com/problems/spiral-matrix/
# Synced by: LinkCode
# Date: 12/1/2026, 3:24:58 AM
# ======================================



class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        while top <= bottom and left <= right:

            # Traverse left to right
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1

            # Traverse top to bottom
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            # Traverse right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    result.append(matrix[bottom][i])
                bottom -= 1

            # Traverse bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1

        return result
