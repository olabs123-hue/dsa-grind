# ======================================
# LeetCode Problem: evaluate reverse polish notation
# Language: python3
# Link: https://leetcode.com/problems/evaluate-reverse-polish-notation/
# Synced by: LinkCode
# Date: 12/6/2026, 6:39:06 AM
# ======================================


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token in {"+", "-", "*", "/"}:
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))
            else:
                stack.append(int(token))

        return stack[-1]