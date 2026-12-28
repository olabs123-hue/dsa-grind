# ======================================
# LeetCode Problem: burst balloons
# Language: python3
# Link: https://leetcode.com/problems/burst-balloons/
# Synced by: LinkCode
# Date: 12/28/2026, 3:35:59 PM
# ======================================


class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        n = len(nums)

        dp = [[0] * n for _ in range(n)]

        for length in range(2, n):
            for left in range(n - length):
                right = left + length

                for k in range(left + 1, right):
                    coins = nums[left] * nums[k] * nums[right]

                    dp[left][right] = max(
                        dp[left][right],
                        dp[left][k] + coins + dp[k][right]
                    )

        return dp[0][n - 1]