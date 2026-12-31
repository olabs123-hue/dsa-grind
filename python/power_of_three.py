# ======================================
# LeetCode Problem: power of three
# Language: python3
# Link: https://leetcode.com/problems/power-of-three/
# Synced by: LinkCode
# Date: 12/31/2026, 2:41:56 AM
# ======================================


class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n <= 0:
            return False

        while n % 3 == 0:
            n //= 3

        return n == 1