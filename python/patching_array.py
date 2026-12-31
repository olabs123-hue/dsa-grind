# ======================================
# LeetCode Problem: patching array
# Language: python3
# Link: https://leetcode.com/problems/patching-array/
# Synced by: LinkCode
# Date: 12/31/2026, 4:33:33 PM
# ======================================


class Solution:
    def minPatches(self, nums: List[int], n: int) -> int:
        missing = 1
        patches = 0
        i = 0

        while missing <= n:
            if i < len(nums) and nums[i] <= missing:
                missing += nums[i]
                i += 1
            else:
                missing += missing
                patches += 1

        return patches