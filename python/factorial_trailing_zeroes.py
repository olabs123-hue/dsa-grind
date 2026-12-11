# ======================================
# LeetCode Problem: factorial trailing zeroes
# Language: python3
# Link: https://leetcode.com/problems/factorial-trailing-zeroes/
# Synced by: LinkCode
# Date: 12/11/2026, 5:19:56 PM
# ======================================


class Solution:
    def trailingZeroes(self, n: int) -> int:
        count = 0

        while n > 0:
            n //= 5
            count += n

        return count