# ======================================
# LeetCode Problem: nim game
# Language: python3
# Link: https://leetcode.com/problems/nim-game/
# Synced by: LinkCode
# Date: 12/24/2026, 2:17:59 AM
# ======================================


class Solution:
    def canWinNim(self, n: int) -> bool:
        return n % 4 != 0