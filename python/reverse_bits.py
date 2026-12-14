# ======================================
# LeetCode Problem: reverse bits
# Language: python3
# Link: https://leetcode.com/problems/reverse-bits/
# Synced by: LinkCode
# Date: 12/14/2026, 10:34:10 AM
# ======================================


class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for _ in range(32):
            result = (result << 1) | (n & 1)
            n >>= 1

        return result