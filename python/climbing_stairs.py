# ======================================
# LeetCode Problem: climbing stairs
# Language: python3
# Link: https://leetcode.com/problems/climbing-stairs/
# Synced by: LinkCode
# Date: 12/1/2026, 3:33:01 AM
# ======================================



class Solution:
    def climbStairs(self, n: int) -> int:
        prev1 = 1
        prev2 = 1

        for i in range(2, n + 1):
            current = prev1 + prev2
            prev1 = prev2
            prev2 = current

        return prev2
