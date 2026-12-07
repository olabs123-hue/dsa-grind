# ======================================
# LeetCode Problem: min stack
# Language: python3
# Link: https://leetcode.com/problems/min-stack/
# Synced by: LinkCode
# Date: 12/7/2026, 7:13:05 AM
# ======================================


class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, val))
        else:
            current_min = min(val, self.stack[-1][1])
            self.stack.append((val, current_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]