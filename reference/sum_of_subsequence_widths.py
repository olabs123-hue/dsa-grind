# ======================================
# LeetCode Problem: sum of subsequence widths
# Language: python3
# Link: https://leetcode.com/problems/sum-of-subsequence-widths/
# Synced by: LinkCode
# Date: 12/1/2026, 11:45:12 AM
# ======================================


class Solution:
    def sumSubseqWidths(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        nums.sort()
        n = len(nums)

        result = 0
        power = 1

        for i in range(n):
            result = (
                result + (nums[i] - nums[n - 1 - i]) * power
            ) % MOD

            power = (power * 2) % MOD

        return result