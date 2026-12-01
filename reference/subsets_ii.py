# ======================================
# LeetCode Problem: subsets ii
# Language: python3
# Link: https://leetcode.com/problems/subsets-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 11:44:45 AM
# ======================================


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        def backtrack(start, path):
            result.append(path[:])

            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue

                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return result