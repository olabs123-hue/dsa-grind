# ======================================
# LeetCode Problem: valid parentheses
# Language: python3
# Link: https://leetcode.com/problems/valid-parentheses/
# Synced by: LinkCode
# Date: 11/30/2026, 8:50:35 PM
# ======================================


class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {')': '(', '}': '{', ']': '['}
        stack = []

        for char in s:
            if char in pairs:
                # Closing bracket: the top of the stack must be its opener
                if not stack or stack.pop() != pairs[char]:
                    return False
            else:
                # Opening bracket: remember it
                stack.append(char)

        # Valid only if every opener was closed
        return not stack 