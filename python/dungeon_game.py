# ======================================
# LeetCode Problem: dungeon game
# Language: python3
# Link: https://leetcode.com/problems/dungeon-game/
# Synced by: LinkCode
# Date: 12/11/2026, 6:15:40 PM
# ======================================


from typing import List

class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        m, n = len(dungeon), len(dungeon[0])

        dp = [float('inf')] * (n + 1)
        dp[n - 1] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                required = min(dp[j], dp[j + 1]) - dungeon[i][j]

                dp[j] = max(1, required)

        return dp[0]