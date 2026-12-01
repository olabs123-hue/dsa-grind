# ======================================
# LeetCode Problem: combinations
# Language: python3
# Link: https://leetcode.com/problems/combinations/
# Synced by: LinkCode
# Date: 12/1/2026, 11:34:46 AM
# ======================================


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start):
            if len(path) == k:
                result.append(path[:])
                return

            # Prune: stop when too few numbers remain to fill the path
            need = k - len(path)
            for i in range(start, n - need + 2):
                path.append(i)
                backtrack(i + 1)
                path.pop()

        backtrack(1)
        return result