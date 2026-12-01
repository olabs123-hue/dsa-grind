# ======================================
# LeetCode Problem: valid number
# Language: python3
# Link: https://leetcode.com/problems/valid-number/
# Synced by: LinkCode
# Date: 12/1/2026, 3:30:47 AM
# ======================================



class Solution:
    def isNumber(self, s: str) -> bool:
        seen_digit = False
        seen_dot = False
        seen_exponent = False

        for i, char in enumerate(s):
            if char.isdigit():
                seen_digit = True

            elif char in ['+', '-']:
                if i > 0 and s[i - 1] not in ['e', 'E']:
                    return False

            elif char == '.':
                if seen_dot or seen_exponent:
                    return False
                seen_dot = True

            elif char in ['e', 'E']:
                if seen_exponent or not seen_digit:
                    return False
                seen_exponent = True
                seen_digit = False

            else:
                return False

        return seen_digit
