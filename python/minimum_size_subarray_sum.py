# ======================================
# LeetCode Problem: minimum size subarray sum
# Language: python3
# Link: https://leetcode.com/problems/minimum-size-subarray-sum/
# Synced by: LinkCode
# Date: 12/16/2026, 1:29:39 AM
# ======================================


from typing import List

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        total = 0
        min_length = float('inf')

        for right in range(len(nums)):
            total += nums[right]

            while total >= target:
                min_length = min(min_length, right - left + 1)
                total -= nums[left]
                left += 1

        return 0 if min_length == float('inf') else min_length