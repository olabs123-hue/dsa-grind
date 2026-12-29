# ======================================
# LeetCode Problem: remove duplicate letters
# Language: python3
# Link: https://leetcode.com/problems/remove-duplicate-letters/
# Synced by: LinkCode
# Date: 12/29/2026, 12:41:16 PM
# ======================================


class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last = {ch: i for i, ch in enumerate(s)}
        stack = []
        seen = set()

        for i, ch in enumerate(s):
            if ch in seen:
                continue

            while stack and stack[-1] > ch and last[stack[-1]] > i:
                seen.remove(stack.pop())

            stack.append(ch)
            seen.add(ch)

        return "".join(stack)