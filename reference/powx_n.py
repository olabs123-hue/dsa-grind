# ======================================
# LeetCode Problem: powx n
# Language: python3
# Link: https://leetcode.com/problems/powx-n/
# Synced by: LinkCode
# Date: 12/1/2026, 3:21:55 AM
# ======================================


class Solution:
    def myPow(self, x: float, n: int) -> float:
        m = -n if n < 0 else n

        result = 1.0
        base = x

        while m > 0:
            if m & 1:
                result *= base
            base *= base
            m >>= 1

        return 1.0 / result if n < 0 else result