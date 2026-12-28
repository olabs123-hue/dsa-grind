# ======================================
# LeetCode Problem: super ugly number
# Language: python3
# Link: https://leetcode.com/problems/super-ugly-number/
# Synced by: LinkCode
# Date: 12/28/2026, 3:54:03 PM
# ======================================


class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        k = len(primes)
        ugly = [1] * n
        pointers = [0] * k
        candidates = primes[:]

        for i in range(1, n):
            ugly[i] = min(candidates)

            for j in range(k):
                if candidates[j] == ugly[i]:
                    pointers[j] += 1
                    candidates[j] = primes[j] * ugly[pointers[j]]

        return ugly[-1] 