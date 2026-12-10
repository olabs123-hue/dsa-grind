# ======================================
# LeetCode Problem: fraction to recurring decimal
# Language: python3
# Link: https://leetcode.com/problems/fraction-to-recurring-decimal/
# Synced by: LinkCode
# Date: 12/10/2026, 5:30:14 PM
# ======================================


class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"

        result = []

        if (numerator < 0) != (denominator < 0):
            result.append("-")

        numerator = abs(numerator)
        denominator = abs(denominator)

        result.append(str(numerator // denominator))
        remainder = numerator % denominator

        if remainder == 0:
            return "".join(result)

        result.append(".")
        seen = {}

        while remainder:
            if remainder in seen:
                result.insert(seen[remainder], "(")
                result.append(")")
                break

            seen[remainder] = len(result)

            remainder *= 10
            result.append(str(remainder // denominator))
            remainder %= denominator

        return "".join(result)