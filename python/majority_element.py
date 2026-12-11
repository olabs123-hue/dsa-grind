# ======================================
# LeetCode Problem: majority element
# Language: python3
# Link: https://leetcode.com/problems/majority-element/
# Synced by: LinkCode
# Date: 12/11/2026, 12:49:38 PM
# ======================================


from typing import List

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate