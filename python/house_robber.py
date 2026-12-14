# ======================================
# LeetCode Problem: house robber
# Language: python3
# Link: https://leetcode.com/problems/house-robber/
# Synced by: LinkCode
# Date: 12/14/2026, 9:28:05 PM
# ======================================


from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2 = 0
        prev1 = 0

        for money in nums:
            current = max(prev1, prev2 + money)
            prev2 = prev1
            prev1 = current

        return prev1