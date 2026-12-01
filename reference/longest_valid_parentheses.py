# ======================================
# LeetCode Problem: longest valid parentheses
# Language: python3
# Link: https://leetcode.com/problems/longest-valid-parentheses/
# Synced by: LinkCode
# Date: 11/30/2026, 8:57:08 PM
# ======================================


class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # The stack holds indices. The bottom is a "base" index just before
        # the current valid stretch.
        stack = [-1]
        longest = 0

        for i, char in enumerate(s):
            if char == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    # This ')' has no matching '(': it becomes the new base
                    stack.append(i)
                else:
                    # The valid stretch runs from just after the stack top to i
                    longest = max(longest, i - stack[-1])

        return longest