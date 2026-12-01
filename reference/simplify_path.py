# ======================================
# LeetCode Problem: simplify path
# Language: python3
# Link: https://leetcode.com/problems/simplify-path/
# Synced by: LinkCode
# Date: 12/1/2026, 11:31:42 AM
# ======================================


class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        for part in path.split('/'):
            if part == '' or part == '.':
                continue            # empty (from "//") or current directory
            if part == '..':
                if stack:
                    stack.pop()     # go up one level, but never above the root
            else:
                stack.append(part)  # a real directory or file name

        return '/' + '/'.join(stack)