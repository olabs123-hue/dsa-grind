# ======================================
# LeetCode Problem: house robber ii
# Language: python3
# Link: https://leetcode.com/problems/house-robber-ii/
# Synced by: LinkCode
# Date: 12/16/2026, 10:38:32 PM
# ======================================


from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]

        def rob_linear(start, end):
            prev2 = 0
            prev1 = 0

            for i in range(start, end):
                current = max(prev1, prev2 + nums[i])
                prev2 = prev1
                prev1 = current

            return prev1

        return max(
            rob_linear(0, n - 1),
            rob_linear(1, n)
        )