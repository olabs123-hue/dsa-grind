# ======================================
# LeetCode Problem: basic calculator
# Language: python3
# Link: https://leetcode.com/problems/basic-calculator/
# Synced by: LinkCode
# Date: 12/19/2026, 10:41:57 PM
# ======================================


class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        result = 0
        num = 0
        sign = 1

        for char in s:
            if char.isdigit():
                num = num * 10 + int(char)

            elif char == "+":
                result += sign * num
                num = 0
                sign = 1

            elif char == "-":
                result += sign * num
                num = 0
                sign = -1

            elif char == "(":
                stack.append(result)
                stack.append(sign)

                result = 0
                sign = 1

            elif char == ")":
                result += sign * num
                num = 0

                result *= stack.pop()
                result += stack.pop()

        return result + sign * num