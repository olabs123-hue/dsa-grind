# ======================================
# LeetCode Problem: flatten nested list iterator
# Language: python3
# Link: https://leetcode.com/problems/flatten-nested-list-iterator/
# Synced by: LinkCode
# Date: 12/9/2026, 12:09:12 PM
# ======================================


class NestedIterator:
    def __init__(self, nestedList: [NestedInteger]):
        self.stack = nestedList[::-1]

    def next(self) -> int:
        self.hasNext()
        return self.stack.pop().getInteger()

    def hasNext(self) -> bool:
        while self.stack:
            top = self.stack[-1]

            if top.isInteger():
                return True

            self.stack.pop()
            self.stack.extend(reversed(top.getList()))

        return False