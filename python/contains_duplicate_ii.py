# ======================================
# LeetCode Problem: contains duplicate ii
# Language: python3
# Link: https://leetcode.com/problems/contains-duplicate-ii/
# Synced by: LinkCode
# Date: 12/18/2026, 1:07:42 PM
# ======================================


from typing import List

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        seen = {}

        for i, num in enumerate(nums):
            if num in seen and i - seen[num] <= k:
                return True

            seen[num] = i

        return False