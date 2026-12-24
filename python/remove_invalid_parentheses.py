# ======================================
# LeetCode Problem: remove invalid parentheses
# Language: python3
# Link: https://leetcode.com/problems/remove-invalid-parentheses/
# Synced by: LinkCode
# Date: 12/24/2026, 6:50:34 PM
# ======================================


class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:

        def isValid(string):
            balance = 0

            for ch in string:
                if ch == '(':
                    balance += 1
                elif ch == ')':
                    balance -= 1

                    if balance < 0:
                        return False

            return balance == 0

        level = {s}

        while level:
            result = [string for string in level
                      if isValid(string)]

            if result:
                return result

            next_level = set()

            for string in level:
                for i, ch in enumerate(string):
                    if ch in '()':
                        next_level.add(
                            string[:i] + string[i + 1:]
                        )

            level = next_level

        return [""]