# ======================================
# LeetCode Problem: decode ways
# Language: python3
# Link: https://leetcode.com/problems/decode-ways/
# Synced by: LinkCode
# Date: 12/1/2026, 11:45:46 AM
# ======================================


class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == "0":
            return 0

        prev2 = 1
        prev1 = 1

        for i in range(1, len(s)):
            current = 0

            if s[i] != "0":
                current += prev1

            if 10 <= int(s[i-1:i+1]) <= 26:
                current += prev2

            prev2 = prev1
            prev1 = current

        return prev1