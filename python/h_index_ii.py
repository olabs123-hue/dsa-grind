# ======================================
# LeetCode Problem: h index ii
# Language: python3
# Link: https://leetcode.com/problems/h-index-ii/
# Synced by: LinkCode
# Date: 12/23/2026, 8:20:25 AM
# ======================================


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2

            if citations[mid] >= n - mid:
                right = mid - 1
            else:
                left = mid + 1

        return n - left