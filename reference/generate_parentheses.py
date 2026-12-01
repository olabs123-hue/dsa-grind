# ======================================
# LeetCode Problem: generate parentheses
# Language: python3
# Link: https://leetcode.com/problems/generate-parentheses/
# Synced by: LinkCode
# Date: 11/30/2026, 8:51:27 PM
# ======================================


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []

        def backtrack(open_count, close_count):
            # A full combination has n opening and n closing brackets
            if len(path) == 2 * n:
                result.append(''.join(path))
                return

            # Add '(' while we still have openers left
            if open_count < n:
                path.append('(')
                backtrack(open_count + 1, close_count)
                path.pop()

            # Add ')' only if it closes a bracket that's already open
            if close_count < open_count:
                path.append(')')
                backtrack(open_count, close_count + 1)
                path.pop()

        backtrack(0, 0)
        return result