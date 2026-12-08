# ======================================
# LeetCode Problem: top k frequent words
# Language: python3
# Link: https://leetcode.com/problems/top-k-frequent-words/
# Synced by: LinkCode
# Date: 12/8/2026, 11:45:03 PM
# ======================================


from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        count = Counter(words)

        return heapq.nsmallest(
            k, count, key=lambda word: (-count[word], word)
        )