# ======================================
# LeetCode Problem: basic calculator ii
# Language: python3
# Link: https://leetcode.com/problems/basic-calculator-ii/
# Synced by: LinkCode
# Date: 12/20/2026, 1:31:23 PM
# ======================================


class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        num = 0
        sign = '+'

        for i, ch in enumerate(s):
            if ch.isdigit():
                num = num * 10 + int(ch)

            if ch in '+-*/' or i == len(s) - 1:
                if sign == '+':
                    stack.append(num)
                elif sign == '-':
                    stack.append(-num)
                elif sign == '*':
                    stack.append(stack.pop() * num)
                elif sign == '/':
                    stack.append(int(stack.pop() / num))

                sign = ch
                num = 0

        return sum(stack)