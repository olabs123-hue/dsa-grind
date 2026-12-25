# ======================================
# LeetCode Problem: range sum query immutable
# Language: python3
# Link: https://leetcode.com/problems/range-sum-query-immutable/
# Synced by: LinkCode
# Date: 12/25/2026, 1:59:39 PM
# ======================================


class NumArray:

    def __init__(self, nums: List[int]):
        self.prefix = [0]

        for num in nums:
            self.prefix.append(self.prefix[-1] + num)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]