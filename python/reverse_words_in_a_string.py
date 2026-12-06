# ======================================
# LeetCode Problem: reverse words in a string
# Language: python3
# Link: https://leetcode.com/problems/reverse-words-in-a-string/
# Synced by: LinkCode
# Date: 12/6/2026, 3:36:13 PM
# ======================================


class Solution:
    def reverseWords(self, s: str) -> str:
        return " ".join(s.split()[::-1])