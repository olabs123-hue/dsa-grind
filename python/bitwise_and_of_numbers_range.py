# ======================================
# LeetCode Problem: bitwise and of numbers range
# Language: python3
# Link: https://leetcode.com/problems/bitwise-and-of-numbers-range/
# Synced by: LinkCode
# Date: 12/15/2026, 10:39:57 AM
# ======================================


class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0

        while left < right:
            left >>= 1
            right >>= 1
            shift += 1

        return left << shift