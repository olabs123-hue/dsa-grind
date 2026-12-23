# ======================================
# LeetCode Problem: peeking iterator
# Language: python3
# Link: https://leetcode.com/problems/peeking-iterator/
# Synced by: LinkCode
# Date: 12/23/2026, 4:50:05 PM
# ======================================


class PeekingIterator:
    def __init__(self, iterator):
        self.iterator = iterator
        self.cached = None
        self.has_cached = False

    def peek(self) -> int:
        if not self.has_cached:
            self.cached = self.iterator.next()
            self.has_cached = True

        return self.cached

    def next(self) -> int:
        if self.has_cached:
            value = self.cached
            self.has_cached = False
            return value

        return self.iterator.next()

    def hasNext(self) -> bool:
        return self.has_cached or self.iterator.hasNext()