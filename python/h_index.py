# ======================================
# LeetCode Problem: h index
# Language: python3
# Link: https://leetcode.com/problems/h-index/
# Synced by: LinkCode
# Date: 12/23/2026, 8:15:11 AM
# ======================================


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        citations.sort(reverse=True)

        h = 0

        for i, citation in enumerate(citations):
            if citation >= i + 1:
                h = i + 1
            else:
                break

        return h