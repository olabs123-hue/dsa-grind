# ======================================
# LeetCode Problem: range sum query mutable
# Language: python3
# Link: https://leetcode.com/problems/range-sum-query-mutable/
# Synced by: LinkCode
# Date: 12/26/2026, 7:16:56 PM
# ======================================


class NumArray:

    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.nums = nums[:]
        self.tree = [0] * (self.n + 1)

        for i, num in enumerate(nums):
            self._add(i + 1, num)

    def _add(self, i, delta):
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def _prefix(self, i):
        total = 0

        while i > 0:
            total += self.tree[i]
            i -= i & -i

        return total

    def update(self, index: int, val: int) -> None:
        delta = val - self.nums[index]
        self.nums[index] = val
        self._add(index + 1, delta)

    def sumRange(self, left: int, right: int) -> int:
        return self._prefix(right + 1) - self._prefix(left)