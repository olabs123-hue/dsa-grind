# ======================================
# LeetCode Problem: move zeroes
# Language: python3
# Link: https://leetcode.com/problems/move-zeroes/
# Synced by: LinkCode
# Date: 12/23/2026, 2:07:31 PM
# ======================================


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        left = 0

        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1