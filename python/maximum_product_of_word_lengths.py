# ======================================
# LeetCode Problem: maximum product of word lengths
# Language: python3
# Link: https://leetcode.com/problems/maximum-product-of-word-lengths/
# Synced by: LinkCode
# Date: 12/29/2026, 2:20:46 PM
# ======================================


class Solution:
    def maxProduct(self, words: List[str]) -> int:
        masks = {}

        for word in words:
            mask = 0

            for ch in word:
                mask |= 1 << (ord(ch) - ord('a'))

            masks[mask] = max(masks.get(mask, 0), len(word))

        result = 0

        for m1 in masks:
            for m2 in masks:
                if m1 & m2 == 0:
                    result = max(result, masks[m1] * masks[m2])

        return result