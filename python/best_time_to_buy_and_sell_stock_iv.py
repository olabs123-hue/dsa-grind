# ======================================
# LeetCode Problem: best time to buy and sell stock iv
# Language: python3
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/
# Synced by: LinkCode
# Date: 12/14/2026, 7:11:28 AM
# ======================================


from typing import List

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)

        if n < 2 or k == 0:
            return 0

        # Unlimited transactions optimization
        if k >= n // 2:
            return sum(
                max(0, prices[i] - prices[i - 1])
                for i in range(1, n)
            )

        buy = [float("-inf")] * (k + 1)
        sell = [0] * (k + 1)

        for price in prices:
            for t in range(1, k + 1):
                buy[t] = max(buy[t], sell[t - 1] - price)
                sell[t] = max(sell[t], buy[t] + price)

        return sell[k]