# ======================================
# LeetCode Problem: best time to buy and sell stock
# Language: python3
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Synced by: LinkCode
# Date: 12/4/2026, 12:45:16 AM
# ======================================


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)

        return max_profit  