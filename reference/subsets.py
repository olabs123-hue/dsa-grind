# ======================================
# LeetCode Problem: subsets
# Language: python3
# Link: https://leetcode.com/problems/subsets/
# Synced by: LinkCode
# Date: 12/1/2026, 11:35:22 AM
# ======================================


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start):
            result.append(path[:])   # every path is a valid subset

            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return result
        