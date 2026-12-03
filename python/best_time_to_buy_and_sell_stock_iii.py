# ======================================
# LeetCode Problem: best time to buy and sell stock iii
# Language: python3
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/
# Synced by: LinkCode
# Date: 12/4/2026, 12:57:13 AM
# ======================================


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy1 = float('-inf')
        sell1 = 0
        buy2 = float('-inf')
        sell2 = 0

        for price in prices:
            buy1 = max(buy1, -price)
            sell1 = max(sell1, buy1 + price)

            buy2 = max(buy2, sell1 - price)
            sell2 = max(sell2, buy2 + price)

        return sell2