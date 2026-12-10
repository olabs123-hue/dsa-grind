# ======================================
# LeetCode Problem: find peak element
# Language: python3
# Link: https://leetcode.com/problems/find-peak-element/
# Synced by: LinkCode
# Date: 12/10/2026, 1:11:12 AM
# ======================================


from typing import List

class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] < nums[mid + 1]:
                left = mid + 1
            else:
                right = mid

        return left