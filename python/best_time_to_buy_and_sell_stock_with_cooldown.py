# ======================================
# LeetCode Problem: best time to buy and sell stock with cooldown
# Language: python3
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
# Synced by: LinkCode
# Date: 12/28/2026, 11:25:22 AM
# ======================================


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        hold = float('-inf')
        sold = float('-inf')
        rest = 0

        for price in prices:
            prev_sold = sold

            sold = hold + price
            hold = max(hold, rest - price)
            rest = max(rest, prev_sold)

        return max(sold, rest)