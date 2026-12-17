# ======================================
# LeetCode Problem: combination sum iii
# Language: python3
# Link: https://leetcode.com/problems/combination-sum-iii/
# Synced by: LinkCode
# Date: 12/17/2026, 11:05:54 PM
# ======================================


from typing import List

class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        result = []

        def backtrack(start, remaining, path):
            if len(path) == k:
                if remaining == 0:
                    result.append(path[:])
                return

            for num in range(start, 10):
                if num > remaining:
                    break

                path.append(num)

                backtrack(num + 1, remaining - num, path)

                path.pop()

        backtrack(1, n, [])

        return result