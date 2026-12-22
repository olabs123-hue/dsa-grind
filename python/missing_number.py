# ======================================
# LeetCode Problem: missing number
# Language: python3
# Link: https://leetcode.com/problems/missing-number/
# Synced by: LinkCode
# Date: 12/22/2026, 7:12:04 PM
# ======================================


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)