# ======================================
# LeetCode Problem: bulls and cows
# Language: python3
# Link: https://leetcode.com/problems/bulls-and-cows/
# Synced by: LinkCode
# Date: 12/24/2026, 12:08:09 PM
# ======================================


from collections import Counter

class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        secret_count = Counter()
        guess_count = Counter()

        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                secret_count[s] += 1
                guess_count[g] += 1

        cows = sum(
            min(secret_count[d], guess_count[d])
            for d in secret_count
        )

        return f"{bulls}A{cows}B"