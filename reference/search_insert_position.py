# ======================================
# LeetCode Problem: search insert position
# Language: python3
# Link: https://leetcode.com/problems/search-insert-position/
# Synced by: LinkCode
# Date: 12/1/2026, 3:14:32 AM
# ======================================


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        # left is the first index whose value is greater than target
        return left