# ======================================
# LeetCode Problem: sqrtx
# Language: python3
# Link: https://leetcode.com/problems/sqrtx/
# Synced by: LinkCode
# Date: 12/1/2026, 3:32:39 AM
# ======================================



class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x

        while left <= right:
            mid = (left + right) // 2

            if mid * mid == x:
                return mid

            elif mid * mid < x:
                left = mid + 1

            else:
                right = mid - 1

        return right
