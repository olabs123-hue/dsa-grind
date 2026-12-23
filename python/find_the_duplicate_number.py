# ======================================
# LeetCode Problem: find the duplicate number
# Language: python3
# Link: https://leetcode.com/problems/find-the-duplicate-number/
# Synced by: LinkCode
# Date: 12/23/2026, 4:58:56 PM
# ======================================


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        slow = nums[0]

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow