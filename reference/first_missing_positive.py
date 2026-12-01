# ======================================
# LeetCode Problem: first missing positive
# Language: python3
# Link: https://leetcode.com/problems/first-missing-positive/
# Synced by: LinkCode
# Date: 12/1/2026, 3:16:59 AM
# ======================================


class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)

        # Place each value v (where 1 <= v <= n) at index v - 1
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                target = nums[i] - 1
                nums[i], nums[target] = nums[target], nums[i]

        # The first index where nums[i] != i + 1 gives the answer
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1