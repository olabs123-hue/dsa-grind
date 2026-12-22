# ======================================
# LeetCode Problem: different ways to add parentheses
# Language: python3
# Link: https://leetcode.com/problems/different-ways-to-add-parentheses/
# Synced by: LinkCode
# Date: 12/22/2026, 8:31:34 AM
# ======================================


from functools import lru_cache

class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:

        @lru_cache(None)
        def solve(expr):
            if expr.isdigit():
                return [int(expr)]

            result = []

            for i, ch in enumerate(expr):
                if ch in "+-*":
                    left = solve(expr[:i])
                    right = solve(expr[i + 1:])

                    for a in left:
                        for b in right:
                            if ch == '+':
                                result.append(a + b)
                            elif ch == '-':
                                result.append(a - b)
                            else:
                                result.append(a * b)

            return result

        return solve(expression)