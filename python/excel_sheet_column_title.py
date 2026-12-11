# ======================================
# LeetCode Problem: excel sheet column title
# Language: python3
# Link: https://leetcode.com/problems/excel-sheet-column-title/
# Synced by: LinkCode
# Date: 12/11/2026, 7:25:54 AM
# ======================================


class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        result = []

        while columnNumber > 0:
            columnNumber -= 1

            remainder = columnNumber % 26
            result.append(chr(ord('A') + remainder))

            columnNumber //= 26

        return "".join(reversed(result))