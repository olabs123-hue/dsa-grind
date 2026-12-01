# ======================================
# LeetCode Problem: search in rotated sorted array
# Language: python3
# Link: https://leetcode.com/problems/search-in-rotated-sorted-array/
# Synced by: LinkCode
# Date: 11/30/2026, 8:57:37 PM
# ======================================


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # One half is always sorted. Find which one.
            if nums[left] <= nums[mid]:
                # Left half [left..mid] is sorted
                if nums[left] <= target < nums[mid]:
                    right = mid - 1   # target is inside the sorted left half
                else:
                    left = mid + 1
            else:
                # Right half [mid..right] is sorted
                if nums[mid] < target <= nums[right]:
                    left = mid + 1    # target is inside the sorted right half
                else:
                    right = mid - 1

        return -1  