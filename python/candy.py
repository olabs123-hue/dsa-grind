# ======================================
# LeetCode Problem: candy
# Language: python3
# Link: https://leetcode.com/problems/candy/
# Synced by: LinkCode
# Date: 12/4/2026, 2:21:14 PM
# ======================================


class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        candies = [1] * n

        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        return sum(candies)