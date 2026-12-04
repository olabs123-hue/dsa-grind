# ======================================
# LeetCode Problem: single number ii
# Language: python3
# Link: https://leetcode.com/problems/single-number-ii/
# Synced by: LinkCode
# Date: 12/4/2026, 2:59:50 PM
# ======================================


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ones = 0
        twos = 0

        for num in nums:
            ones = (ones ^ num) & ~twos
            twos = (twos ^ num) & ~ones

        return ones