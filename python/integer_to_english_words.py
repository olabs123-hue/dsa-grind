# ======================================
# LeetCode Problem: integer to english words
# Language: python3
# Link: https://leetcode.com/problems/integer-to-english-words/
# Synced by: LinkCode
# Date: 12/23/2026, 7:59:38 AM
# ======================================


class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"

        below20 = [
            "", "One", "Two", "Three", "Four",
            "Five", "Six", "Seven", "Eight", "Nine",
            "Ten", "Eleven", "Twelve", "Thirteen",
            "Fourteen", "Fifteen", "Sixteen",
            "Seventeen", "Eighteen", "Nineteen"
        ]

        tens = [
            "", "", "Twenty", "Thirty", "Forty",
            "Fifty", "Sixty", "Seventy", "Eighty",
            "Ninety"
        ]

        def helper(n):
            if n < 20:
                return below20[n]

            if n < 100:
                return (tens[n // 10] + " " +
                        helper(n % 10)).strip()

            if n < 1000:
                return (below20[n // 100] + " Hundred " +
                        helper(n % 100)).strip()

            for value, word in [
                (10**9, "Billion"),
                (10**6, "Million"),
                (10**3, "Thousand")
            ]:
                if n >= value:
                    return (helper(n // value) + " " +
                            word + " " +
                            helper(n % value)).strip()

        return helper(num)