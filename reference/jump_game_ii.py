# ======================================
# LeetCode Problem: jump game ii
# Language: python3
# Link: https://leetcode.com/problems/jump-game-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 3:18:21 AM
# ======================================


class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        current_end = 0   # the farthest index reachable with `jumps` jumps
        farthest = 0      # the farthest index reachable with `jumps + 1` jumps

        # No need to jump from the last index
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])

            # Reached the edge of the current jump's range: take another jump
            if i == current_end:
                jumps += 1
                current_end = farthest

        return jumps