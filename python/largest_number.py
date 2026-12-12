# ======================================
# LeetCode Problem: largest number
# Language: python3
# Link: https://leetcode.com/problems/largest-number/
# Synced by: LinkCode
# Date: 12/12/2026, 12:31:38 PM
# ======================================


from typing import List
from functools import cmp_to_key

class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        nums = list(map(str, nums))

        def compare(a, b):
            if a + b > b + a:
                return -1
            elif a + b < b + a:
                return 1
            return 0

        nums.sort(key=cmp_to_key(compare))

        if nums[0] == "0":
            return "0"

        return "".join(nums)