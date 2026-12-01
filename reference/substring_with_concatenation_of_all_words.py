# ======================================
# LeetCode Problem: substring with concatenation of all words
# Language: python3
# Link: https://leetcode.com/problems/substring-with-concatenation-of-all-words/
# Synced by: LinkCode
# Date: 11/30/2026, 8:56:22 PM
# ======================================


from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []

        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        need = Counter(words)
        result = []

        # Try each possible alignment (offset) of word boundaries
        for offset in range(word_len):
            left = offset
            seen = Counter()
            count = 0

            for right in range(offset, len(s) - word_len + 1, word_len):
                word = s[right:right + word_len]

                if word in need:
                    seen[word] += 1
                    count += 1

                    # Too many copies of this word: shrink from the left
                    while seen[word] > need[word]:
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        count -= 1
                        left += word_len

                    # Window holds exactly all the words
                    if count == num_words:
                        result.append(left)
                        # Slide forward by one word
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        count -= 1
                        left += word_len
                else:
                    # A word that isn't in the list breaks the window
                    seen.clear()
                    count = 0
                    left = right + word_len

        return result