# ======================================
# LeetCode Problem: word break ii
# Language: python3
# Link: https://leetcode.com/problems/word-break-ii/
# Synced by: LinkCode
# Date: 12/5/2026, 12:48:58 AM
# ======================================


from functools import lru_cache

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        words = set(wordDict)
        n = len(s)
        max_len = max(map(len, wordDict))

        @lru_cache(None)
        def dfs(start):
            if start == n:
                return [""]

            result = []

            for end in range(start + 1, min(n, start + max_len) + 1):
                word = s[start:end]

                if word in words:
                    for suffix in dfs(end):
                        if suffix:
                            result.append(word + " " + suffix)
                        else:
                            result.append(word)

            return result

        return dfs(0)