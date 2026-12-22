# ======================================
# LeetCode Problem: single number iii
# Language: python3
# Link: https://leetcode.com/problems/single-number-iii/
# Synced by: LinkCode
# Date: 12/22/2026, 11:03:48 AM
# ======================================


class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        xor = 0

        for num in nums:
            xor ^= num

        diff = xor & -xor

        a = b = 0

        for num in nums:
            if num & diff:
                a ^= num
            else:
                b ^= num

        return [a, b]