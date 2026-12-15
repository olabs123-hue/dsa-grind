# ======================================
# LeetCode Problem: happy number
# Language: python3
# Link: https://leetcode.com/problems/happy-number/
# Synced by: LinkCode
# Date: 12/15/2026, 10:47:47 AM
# ======================================


class Solution:
    def isHappy(self, n: int) -> bool:

        def nextNumber(num):
            total = 0

            while num:
                digit = num % 10
                total += digit * digit
                num //= 10

            return total

        slow = n
        fast = nextNumber(n)

        while fast != 1 and slow != fast:
            slow = nextNumber(slow)
            fast = nextNumber(nextNumber(fast))

        return fast == 1