# ======================================
# LeetCode Problem: combination sum ii
# Language: python3
# Link: https://leetcode.com/problems/combination-sum-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 3:16:36 AM
# ======================================


class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(path[:])
                return

            for i in range(start, len(candidates)):
                # Skip repeated values at the same depth to avoid duplicate combinations
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # Sorted, so every later number is also too big
                if candidates[i] > remaining:
                    break

                path.append(candidates[i])
                backtrack(i + 1, remaining - candidates[i])  # i + 1: each number used once
                path.pop()

        backtrack(0, target)
        return result