# ======================================
# LeetCode Problem: letter combinations of a phone number
# Language: python3
# Link: https://leetcode.com/problems/letter-combinations-of-a-phone-number/
# Synced by: LinkCode
# Date: 11/30/2026, 8:49:35 PM
# ======================================


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        phone = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz',
        }

        result = []
        path = []

        def backtrack(index):
            # A full combination has one letter per digit
            if index == len(digits):
                result.append(''.join(path))
                return

            for letter in phone[digits[index]]:
                path.append(letter)
                backtrack(index + 1)
                path.pop()  # undo the choice

        backtrack(0)
        return result