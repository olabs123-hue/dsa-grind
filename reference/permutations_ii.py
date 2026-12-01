# ======================================
# LeetCode Problem: permutations ii
# Language: python3
# Link: https://leetcode.com/problems/permutations-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 3:18:48 AM
# ======================================


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        used = [False] * n
        result = []
        path = []

        def backtrack():
            if len(path) == n:
                result.append(path[:])
                return

            for i in range(n):
                if used[i]:
                    continue

                # Skip a duplicate unless its identical predecessor is already in the path
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue

                used[i] = True
                path.append(nums[i])
                backtrack()
                path.pop()
                used[i] = False

        backtrack()
        return result