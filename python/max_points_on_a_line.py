# ======================================
# LeetCode Problem: max points on a line
# Language: python3
# Link: https://leetcode.com/problems/max-points-on-a-line/
# Synced by: LinkCode
# Date: 12/6/2026, 6:19:02 AM
# ======================================


from collections import defaultdict
from math import gcd

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        if n <= 2:
            return n

        result = 1

        for i in range(n):
            slopes = defaultdict(int)
            x1, y1 = points[i]

            for j in range(i + 1, n):
                x2, y2 = points[j]

                dx = x2 - x1
                dy = y2 - y1

                g = gcd(dx, dy)
                dx //= g
                dy //= g

                if dx < 0:
                    dx = -dx
                    dy = -dy

                if dx == 0:
                    dy = 1

                slopes[(dy, dx)] += 1

                result = max(result, slopes[(dy, dx)] + 1)

        return result