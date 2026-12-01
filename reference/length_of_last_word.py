# ======================================
# LeetCode Problem: length of last word
# Language: python3
# Link: https://leetcode.com/problems/length-of-last-word/
# Synced by: LinkCode
# Date: 12/1/2026, 3:27:31 AM
# ======================================



class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        length = 0

        for i in range(len(s) - 1, -1, -1):
            if s[i] != " ":
                length += 1
            elif length > 0:
                break

        return length
