# ======================================
# LeetCode Problem: kth largest element in an array
# Language: python3
# Link: https://leetcode.com/problems/kth-largest-element-in-an-array/
# Synced by: LinkCode
# Date: 12/17/2026, 6:47:50 PM
# ======================================


from typing import List
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []

        for num in nums:
            heapq.heappush(heap, num)

            if len(heap) > k:
                heapq.heappop(heap)

        return heap[0]