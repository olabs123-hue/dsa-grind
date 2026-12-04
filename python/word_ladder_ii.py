# ======================================
# LeetCode Problem: word ladder ii
# Language: python3
# Link: https://leetcode.com/problems/word-ladder-ii/
# Synced by: LinkCode
# Date: 12/4/2026, 6:48:43 AM
# ======================================


from collections import defaultdict

class Solution:
    def findLadders(self, beginWord: str, endWord: str,
                    wordList: List[str]) -> List[List[str]]:

        words = set(wordList)

        if endWord not in words:
            return []

        parents = defaultdict(set)
        level = {beginWord}
        words.discard(beginWord)

        while level and endWord not in parents:
            next_level = set()

            for word in level:
                for i in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        if c == word[i]:
                            continue

                        new_word = word[:i] + c + word[i + 1:]

                        if new_word in words:
                            next_level.add(new_word)
                            parents[new_word].add(word)

            words -= next_level
            level = next_level

        result = []

        def backtrack(word, path):
            if word == beginWord:
                result.append(path[::-1])
                return

            for parent in parents[word]:
                path.append(parent)
                backtrack(parent, path)
                path.pop()

        if endWord in parents:
            backtrack(endWord, [endWord])

        return result