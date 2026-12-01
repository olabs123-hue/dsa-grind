# ======================================
# LeetCode Problem: count and say
# Language: python3
# Link: https://leetcode.com/problems/count-and-say/
# Synced by: LinkCode
# Date: 12/1/2026, 3:15:35 AM
# ======================================


class Solution:
    def countAndSay(self, n: int) -> str:
        result = "1"

        for _ in range(n - 1):
            next_result = []
            i = 0

            while i < len(result):
                digit = result[i]
                count = 0

                # Count the run of identical digits
                while i < len(result) and result[i] == digit:
                    count += 1
                    i += 1

                next_result.append(str(count))
                next_result.append(digit)

            result = ''.join(next_result)

        return result