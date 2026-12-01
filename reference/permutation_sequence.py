# ======================================
# LeetCode Problem: permutation sequence
# Language: python3
# Link: https://leetcode.com/problems/permutation-sequence/
# Synced by: LinkCode
# Date: 12/1/2026, 3:28:21 AM
# ======================================



class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        numbers = list(range(1, n + 1))
        factorial = 1

        for i in range(1, n):
            factorial *= i

        k -= 1
        result = []

        for i in range(n, 0, -1):
            index = k // factorial
            result.append(str(numbers.pop(index)))

            k %= factorial

            if i > 1:
                factorial //= (i - 1)

        return "".join(result)
