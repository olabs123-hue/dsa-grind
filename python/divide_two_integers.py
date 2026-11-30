# ======================================
# LeetCode Problem: divide two integers
# Language: python3
# Link: https://leetcode.com/problems/divide-two-integers/
# Synced by: LinkCode
# Date: 11/30/2026, 8:56:04 PM
# ======================================


class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        # The only overflow case: -2^31 / -1 = 2^31, which doesn't fit
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        negative = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)

        quotient = 0
        # Subtract the largest shifted divisor that fits, from high bits to low
        for shift in range(31, -1, -1):
            if (b << shift) <= a:
                a -= b << shift
                quotient += 1 << shift

        return -quotient if negative else quotient   