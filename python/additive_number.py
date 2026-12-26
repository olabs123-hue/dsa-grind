# ======================================
# LeetCode Problem: additive number
# Language: python3
# Link: https://leetcode.com/problems/additive-number/
# Synced by: LinkCode
# Date: 12/26/2026, 2:54:17 PM
# ======================================


class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)

        for i in range(1, n):
            if num[0] == '0' and i > 1:
                break

            for j in range(i + 1, n):
                if num[i] == '0' and j > i + 1:
                    break

                a = int(num[:i])
                b = int(num[i:j])
                k = j

                while k < n:
                    c = str(a + b)

                    if not num.startswith(c, k):
                        break

                    k += len(c)
                    a, b = b, int(c)

                if k == n:
                    return True

        return False