# ======================================
# LeetCode Problem: merge intervals
# Language: python3
# Link: https://leetcode.com/problems/merge-intervals/
# Synced by: LinkCode
# Date: 12/1/2026, 3:26:07 AM
# ======================================



class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])

        result = []

        for start, end in intervals:
            if not result or start > result[-1][1]:
                result.append([start, end])
            else:
                result[-1][1] = max(result[-1][1], end)

        return result
