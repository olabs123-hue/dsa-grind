# ======================================
# LeetCode Problem: add digits
# Language: python3
# Link: https://leetcode.com/problems/add-digits/
# Synced by: LinkCode
# Date: 12/22/2026, 10:57:02 AM
# ======================================


class Solution:
    def addDigits(self, num: int) -> int:
        if num == 0:
            return 0

        return 1 + (num - 1) % 9