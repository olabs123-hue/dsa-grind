# ======================================
# LeetCode Problem: largest rectangle in histogram
# Language: python3
# Link: https://leetcode.com/problems/largest-rectangle-in-histogram/
# Synced by: LinkCode
# Date: 12/1/2026, 11:41:49 AM
# ======================================


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for i in range(len(heights) + 1):
            h = heights[i] if i < len(heights) else 0

            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)

            stack.append(i)

        return max_area