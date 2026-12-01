# ======================================
# LeetCode Problem: jump game
# Language: python3
# Link: https://leetcode.com/problems/jump-game/
# Synced by: LinkCode
# Date: 12/1/2026, 3:25:44 AM
# ======================================



class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_reach = 0

        for i in range(len(nums)):
            if i > max_reach:
                return False

            max_reach = max(max_reach, i + nums[i])

            if max_reach >= len(nums) - 1:
                return True

        return True

