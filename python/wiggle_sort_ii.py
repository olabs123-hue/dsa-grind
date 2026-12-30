# ======================================
# LeetCode Problem: wiggle sort ii
# Language: python3
# Link: https://leetcode.com/problems/wiggle-sort-ii/
# Synced by: LinkCode
# Date: 12/30/2026, 6:23:02 PM
# ======================================


class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        arr = sorted(nums)
        mid = (len(nums) + 1) // 2

        nums[::2] = arr[:mid][::-1]
        nums[1::2] = arr[mid:][::-1]