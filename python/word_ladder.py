# ======================================
# LeetCode Problem: word ladder
# Language: python3
# Link: https://leetcode.com/problems/word-ladder/
# Synced by: LinkCode
# Date: 12/4/2026, 7:01:24 AM
# ======================================


class Solution:
    def ladderLength(self, beginWord: str, endWord: str,
                     wordList: List[str]) -> int:

        words = set(wordList)

        if endWord not in words:
            return 0

        front = {beginWord}
        back = {endWord}
        length = 1

        words.discard(beginWord)
        words.discard(endWord)

        while front and back:
            if len(front) > len(back):
                front, back = back, front

            next_level = set()

            for word in front:
                for i in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        if c == word[i]:
                            continue

                        new_word = word[:i] + c + word[i + 1:]

                        if new_word in back:
                            return length + 1

                        if new_word in words:
                            next_level.add(new_word)
                            words.remove(new_word)

            front = next_level
            length += 1

        return 0