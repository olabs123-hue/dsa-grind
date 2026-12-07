# ======================================
# LeetCode Problem: remove all adjacent duplicates in string ii
# Language: python3
# Link: https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/
# Synced by: LinkCode
# Date: 12/7/2026, 11:39:18 PM
# ======================================


class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = []

        for char in s:
            if stack and stack[-1][0] == char:
                stack[-1][1] += 1
            else:
                stack.append([char, 1])

            if stack[-1][1] == k:
                stack.pop()

        return "".join(char * count for char, count in stack)