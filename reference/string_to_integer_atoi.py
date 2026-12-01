# ======================================
# LeetCode Problem: string to integer atoi
# Language: python3
# Link: https://leetcode.com/problems/string-to-integer-atoi/
# Synced by: LinkCode
# Date: 11/30/2026, 8:44:40 PM
# ======================================


class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        i, n = 0, len(s)

        # 1. Skip leading whitespace
        while i < n and s[i] == ' ':
            i += 1

        # 2. Read the sign
        sign = 1
        if i < n and s[i] in '+-':
            if s[i] == '-':
                sign = -1
            i += 1

        # 3. Read digits, stopping at the first non-digit
        result = 0
        while i < n and s[i].isdigit():
            result = result * 10 + int(s[i])

            # 4. Clamp as soon as the value goes out of range
            if sign * result > INT_MAX:
                return INT_MAX
            if sign * result < INT_MIN:
                return INT_MIN

            i += 1

        return sign * result    