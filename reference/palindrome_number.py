# ======================================
# LeetCode Problem: palindrome number
# Language: python3
# Link: https://leetcode.com/problems/palindrome-number/
# Synced by: LinkCode
# Date: 11/30/2026, 8:46:14 PM
# ======================================


class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Negatives, and numbers ending in 0 (except 0 itself), can't be palindromes
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10

        # Even length: x == reversed_half
        # Odd length: the middle digit ends up in reversed_half, so drop it with // 10
        return x == reversed_half or x == reversed_half // 10