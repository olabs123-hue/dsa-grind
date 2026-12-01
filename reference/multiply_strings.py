# ======================================
# LeetCode Problem: multiply strings
# Language: python3
# Link: https://leetcode.com/problems/multiply-strings/
# Synced by: LinkCode
# Date: 12/1/2026, 3:17:29 AM
# ======================================


class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        result = [0] * (m + n)  # the product has at most m + n digits

        # Multiply digit by digit, from the least significant end
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                product = (ord(num1[i]) - ord('0')) * (ord(num2[j]) - ord('0'))

                # Digits i and j contribute to positions i + j and i + j + 1
                total = product + result[i + j + 1]
                result[i + j + 1] = total % 10
                result[i + j] += total // 10

        # Strip leading zeros and convert to a string
        start = 0
        while start < len(result) - 1 and result[start] == 0:
            start += 1

        return ''.join(map(str, result[start:]))