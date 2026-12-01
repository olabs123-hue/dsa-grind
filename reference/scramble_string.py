# ======================================
# LeetCode Problem: scramble string
# Language: python3
# Link: https://leetcode.com/problems/scramble-string/
# Synced by: LinkCode
# Date: 12/1/2026, 11:43:01 AM
# ======================================


from functools import lru_cache

class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:

        @lru_cache(None)
        def dfs(a, b):
            if a == b:
                return True

            if sorted(a) != sorted(b):
                return False

            n = len(a)

            for i in range(1, n):
                # Without swapping
                if dfs(a[:i], b[:i]) and dfs(a[i:], b[i:]):
                    return True

                # With swapping
                if dfs(a[:i], b[n-i:]) and dfs(a[i:], b[:n-i]):
                    return True

            return False

        return dfs(s1, s2)