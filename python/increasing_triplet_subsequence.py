# ======================================
# LeetCode Problem: increasing triplet subsequence
# Language: python3
# Link: https://leetcode.com/problems/increasing-triplet-subsequence/
# Synced by: LinkCode
# Date: 12/31/2026, 6:10:35 PM
# ======================================


class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        first = second = float('inf')

        for num in nums:
            if num <= first:
                first = num
            elif num <= second:
                second = num
            else:
                return True

        return False