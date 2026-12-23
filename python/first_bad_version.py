# ======================================
# LeetCode Problem: first bad version
# Language: python3
# Link: https://leetcode.com/problems/first-bad-version/
# Synced by: LinkCode
# Date: 12/23/2026, 8:36:31 AM
# ======================================


class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n

        while left < right:
            mid = left + (right - left) // 2

            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1

        return left