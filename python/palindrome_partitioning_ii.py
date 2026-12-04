# ======================================
# LeetCode Problem: palindrome partitioning ii
# Language: python3
# Link: https://leetcode.com/problems/palindrome-partitioning-ii/
# Synced by: LinkCode
# Date: 12/4/2026, 12:46:11 PM
# ======================================


class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        cuts = list(range(n))

        for center in range(n):

            # Odd-length palindromes
            left = right = center

            while left >= 0 and right < n and s[left] == s[right]:
                cuts[right] = min(
                    cuts[right],
                    cuts[left - 1] + 1 if left > 0 else 0
                )

                left -= 1
                right += 1

            # Even-length palindromes
            left, right = center, center + 1

            while left >= 0 and right < n and s[left] == s[right]:
                cuts[right] = min(
                    cuts[right],
                    cuts[left - 1] + 1 if left > 0 else 0
                )

                left -= 1
                right += 1

        return cuts[-1]