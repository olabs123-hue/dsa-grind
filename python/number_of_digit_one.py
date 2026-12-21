# ======================================
# LeetCode Problem: number of digit one
# Language: python3
# Link: https://leetcode.com/problems/number-of-digit-one/
# Synced by: LinkCode
# Date: 12/21/2026, 6:54:28 PM
# ======================================


class Solution:
    def countDigitOne(self, n: int) -> int:
        count = 0
        factor = 1

        while factor <= n:
            lower = n % factor
            current = (n // factor) % 10
            higher = n // (factor * 10)

            if current == 0:
                count += higher * factor
            elif current == 1:
                count += higher * factor + lower + 1
            else:
                count += (higher + 1) * factor

            factor *= 10

        return count