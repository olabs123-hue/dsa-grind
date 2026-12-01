# ======================================
# LeetCode Problem: remove element
# Language: python3
# Link: https://leetcode.com/problems/remove-element/
# Synced by: LinkCode
# Date: 11/30/2026, 8:55:09 PM
# ======================================


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        write = 0  # next position to write a kept value

        for read in range(len(nums)):
            if nums[read] != val:
                nums[write] = nums[read]
                write += 1

        return write