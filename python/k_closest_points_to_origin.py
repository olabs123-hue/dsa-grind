# ======================================
# LeetCode Problem: k closest points to origin
# Language: python3
# Link: https://leetcode.com/problems/k-closest-points-to-origin/
# Synced by: LinkCode
# Date: 12/7/2026, 11:38:38 AM
# ======================================


import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for x, y in points:
            distance = x * x + y * y

            heapq.heappush(heap, (-distance, x, y))

            if len(heap) > k:
                heapq.heappop(heap)

        return [[x, y] for _, x, y in heap]