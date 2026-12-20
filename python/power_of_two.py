# ======================================
# LeetCode Problem: power of two
# Language: python3
# Link: https://leetcode.com/problems/power-of-two/
# Synced by: LinkCode
# Date: 12/20/2026, 6:26:11 PM
# ======================================


class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        return n > 0 and (n & (n - 1)) == 0