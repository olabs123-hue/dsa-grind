# ======================================
# LeetCode Problem: two sum ii input array is sorted
# Language: python3
# Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
# Synced by: LinkCode
# Date: 12/11/2026, 12:48:13 AM
# ======================================


from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]

            elif total < target:
                left += 1

            else:
                right -= 1

        return []