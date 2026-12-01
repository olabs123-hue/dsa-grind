# ======================================
# LeetCode Problem: remove duplicates from sorted array
# Language: python3
# Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
# Synced by: LinkCode
# Date: 11/30/2026, 8:53:47 PM
# ======================================


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0

        write = 1  # next position to write a unique value

        for read in range(1, len(nums)):
            if nums[read] != nums[read - 1]:
                nums[write] = nums[read]
                write += 1

        return write