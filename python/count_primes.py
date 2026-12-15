# ======================================
# LeetCode Problem: count primes
# Language: python3
# Link: https://leetcode.com/problems/count-primes/
# Synced by: LinkCode
# Date: 12/15/2026, 11:58:13 AM
# ======================================


class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0

        is_prime = [True] * n
        is_prime[0] = is_prime[1] = False

        p = 2

        while p * p < n:
            if is_prime[p]:
                for multiple in range(p * p, n, p):
                    is_prime[multiple] = False

            p += 1

        return sum(is_prime)