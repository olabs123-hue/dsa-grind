# ======================================
# LeetCode Problem: verify preorder serialization of a binary tree
# Language: python3
# Link: https://leetcode.com/problems/verify-preorder-serialization-of-a-binary-tree/
# Synced by: LinkCode
# Date: 12/31/2026, 5:24:29 PM
# ======================================


class Solution:
    def isValidSerialization(self, preorder: str) -> bool:
        slots = 1

        for node in preorder.split(','):
            slots -= 1

            if slots < 0:
                return False

            if node != '#':
                slots += 2

        return slots == 0