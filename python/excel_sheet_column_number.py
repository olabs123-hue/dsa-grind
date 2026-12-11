# ======================================
# LeetCode Problem: excel sheet column number
# Language: python3
# Link: https://leetcode.com/problems/excel-sheet-column-number/
# Synced by: LinkCode
# Date: 12/11/2026, 1:21:16 PM
# ======================================


class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        result = 0

        for char in columnTitle:
            result = result * 26 + ord(char) - ord('A') + 1

        return result