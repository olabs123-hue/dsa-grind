# ======================================
# LeetCode Problem: unique binary search trees
# Language: python3
# Link: https://leetcode.com/problems/unique-binary-search-trees/
# Synced by: LinkCode
# Date: 12/1/2026, 11:49:52 AM
# ======================================


class Solution:
    def numTrees(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = dp[1] = 1

        for nodes in range(2, n + 1):
            for root in range(1, nodes + 1):
                left = root - 1
                right = nodes - root

                dp[nodes] += dp[left] * dp[right]

        return dp[n]