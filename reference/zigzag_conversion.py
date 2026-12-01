# ======================================
# LeetCode Problem: zigzag conversion
# Language: python3
# Link: https://leetcode.com/problems/zigzag-conversion/
# Synced by: LinkCode
# Date: 11/30/2026, 8:44:10 PM
# ======================================


class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        rows = [''] * numRows
        row = 0
        step = 1  # +1 going down, -1 going up

        for char in s:
            rows[row] += char

            # Reverse direction at the top and bottom rows
            if row == 0:
                step = 1
            elif row == numRows - 1:
                step = -1

            row += step

        return ''.join(rows)