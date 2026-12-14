# ======================================
# LeetCode Problem: number of 1 bits
# Language: python3
# Link: https://leetcode.com/problems/number-of-1-bits/
# Synced by: LinkCode
# Date: 12/14/2026, 12:55:45 PM
# ======================================


class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0

        while n:
            n &= n - 1
            count += 1

        return count