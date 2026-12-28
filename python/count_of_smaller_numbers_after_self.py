# ======================================
# LeetCode Problem: count of smaller numbers after self
# Language: python3
# Link: https://leetcode.com/problems/count-of-smaller-numbers-after-self/
# Synced by: LinkCode
# Date: 12/28/2026, 5:38:55 PM
# ======================================


class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        ranks = {
            num: i + 1
            for i, num in enumerate(sorted(set(nums)))
        }

        n = len(ranks)
        tree = [0] * (n + 1)

        def update(i):
            while i <= n:
                tree[i] += 1
                i += i & -i

        def query(i):
            total = 0

            while i > 0:
                total += tree[i]
                i -= i & -i

            return total

        result = [0] * len(nums)

        for i in range(len(nums) - 1, -1, -1):
            rank = ranks[nums[i]]
            result[i] = query(rank - 1)
            update(rank)

        return result