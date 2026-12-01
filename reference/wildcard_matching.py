# ======================================
# LeetCode Problem: wildcard matching
# Language: python3
# Link: https://leetcode.com/problems/wildcard-matching/
# Synced by: LinkCode
# Date: 12/1/2026, 3:17:54 AM
# ======================================


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        i = j = 0
        star_idx = -1   # position of the last '*' seen in p
        match_idx = 0   # position in s where that '*' started matching

        while i < len(s):
            if j < len(p) and (p[j] == s[i] or p[j] == '?'):
                # Characters match: advance both
                i += 1
                j += 1
            elif j < len(p) and p[j] == '*':
                # Record the star; first try matching it with nothing
                star_idx = j
                match_idx = i
                j += 1
            elif star_idx != -1:
                # Mismatch, but an earlier '*' can absorb one more character
                j = star_idx + 1
                match_idx += 1
                i = match_idx
            else:
                return False

        # Any pattern characters left must all be '*'
        while j < len(p) and p[j] == '*':
            j += 1

        return j == len(p)