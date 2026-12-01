# ======================================
# LeetCode Problem: find the index of the first occurrence in a string
# Language: python3
# Link: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
# Synced by: LinkCode
# Date: 11/30/2026, 8:55:36 PM
# ======================================


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0

        n, m = len(haystack), len(needle)

        for i in range(n - m + 1):
            if haystack[i:i + m] == needle:
                return i

        return -1