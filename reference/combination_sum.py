# ======================================
# LeetCode Problem: combination sum
# Language: python3
# Link: https://leetcode.com/problems/combination-sum/
# Synced by: LinkCode
# Date: 12/1/2026, 3:16:11 AM
# ======================================


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(path[:])
                return

            for i in range(start, len(candidates)):
                num = candidates[i]

                # Sorted, so every later number is also too big
                if num > remaining:
                    break

                path.append(num)
                backtrack(i, remaining - num)  # i, not i + 1: reuse is allowed
                path.pop()

        backtrack(0, target)
        return result