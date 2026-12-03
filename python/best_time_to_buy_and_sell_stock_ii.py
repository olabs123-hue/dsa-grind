# ======================================
# LeetCode Problem: best time to buy and sell stock ii
# Language: python3
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
# Synced by: LinkCode
# Date: 12/4/2026, 12:48:42 AM
# ======================================


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]

        return profit