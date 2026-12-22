# ======================================
# LeetCode Problem: ugly number
# Language: python3
# Link: https://leetcode.com/problems/ugly-number/
# Synced by: LinkCode
# Date: 12/22/2026, 7:00:08 PM
# ======================================


class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False

        for factor in [2, 3, 5]:
            while n % factor == 0:
                n //= factor

        return n == 1