# ======================================
# LeetCode Problem: maximal rectangle
# Language: python3
# Link: https://leetcode.com/problems/maximal-rectangle/
# Synced by: LinkCode
# Date: 12/1/2026, 11:42:12 AM
# ======================================


class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        cols = len(matrix[0])
        heights = [0] * (cols + 1)
        max_area = 0

        for row in matrix:
            for i in range(cols):
                if row[i] == "1":
                    heights[i] += 1
                else:
                    heights[i] = 0

            stack = []

            for i in range(cols + 1):
                while stack and heights[stack[-1]] > heights[i]:
                    height = heights[stack.pop()]
                    width = i if not stack else i - stack[-1] - 1
                    max_area = max(max_area, height * width)

                stack.append(i)

        return max_area