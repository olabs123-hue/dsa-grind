# ======================================
# LeetCode Problem: remove duplicates from sorted array ii
# Language: python3
# Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 11:35:45 AM
# ======================================


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write = 0

        for num in nums:
            # Keep num unless it would create a third copy
            if write < 2 or num != nums[write - 2]:
                nums[write] = num
                write += 1

        return write