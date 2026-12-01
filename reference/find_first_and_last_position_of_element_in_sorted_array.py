# ======================================
# LeetCode Problem: find first and last position of element in sorted array
# Language: python3
# Link: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
# Synced by: LinkCode
# Date: 11/30/2026, 8:59:41 PM
# ======================================



class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def binarySearch(findFirst):
            left, right = 0, len(nums) - 1
            result = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    result = mid

                    if findFirst:
                        right = mid - 1
                    else:
                        left = mid + 1

                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            return result

        return [binarySearch(True), binarySearch(False)]
