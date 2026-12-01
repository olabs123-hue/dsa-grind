# ======================================
# LeetCode Problem: plus one
# Language: python3
# Link: https://leetcode.com/problems/plus-one/
# Synced by: LinkCode
# Date: 12/1/2026, 3:31:14 AM
# ======================================



class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits

            digits[i] = 0

        return [1] + digits
