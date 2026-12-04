# ======================================
# LeetCode Problem: single number
# Language: python3
# Link: https://leetcode.com/problems/single-number/
# Synced by: LinkCode
# Date: 12/4/2026, 2:21:56 PM
# ======================================


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        result = 0

        for num in nums:
            result ^= num

        return result