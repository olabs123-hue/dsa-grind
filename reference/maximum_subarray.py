# ======================================
# LeetCode Problem: maximum subarray
# Language: python3
# Link: https://leetcode.com/problems/maximum-subarray/
# Synced by: LinkCode
# Date: 12/1/2026, 3:24:23 AM
# ======================================



class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):
            current_sum = max(nums[i], current_sum + nums[i])
            max_sum = max(max_sum, current_sum)

        return max_sum
