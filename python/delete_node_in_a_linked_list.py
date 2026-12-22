# ======================================
# LeetCode Problem: delete node in a linked list
# Language: python3
# Link: https://leetcode.com/problems/delete-node-in-a-linked-list/
# Synced by: LinkCode
# Date: 12/22/2026, 8:03:48 AM
# ======================================


class Solution:
    def deleteNode(self, node):
        node.val = node.next.val
        node.next = node.next.next