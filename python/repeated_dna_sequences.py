# ======================================
# LeetCode Problem: repeated dna sequences
# Language: python3
# Link: https://leetcode.com/problems/repeated-dna-sequences/
# Synced by: LinkCode
# Date: 12/14/2026, 6:36:17 AM
# ======================================


from typing import List

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        seen = set()
        repeated = set()

        for i in range(len(s) - 9):
            sequence = s[i:i + 10]

            if sequence in seen:
                repeated.add(sequence)
            else:
                seen.add(sequence)

        return list(repeated)