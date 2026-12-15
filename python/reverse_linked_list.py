# ======================================
# LeetCode Problem: reverse linked list
# Language: python3
# Link: https://leetcode.com/problems/reverse-linked-list/
# Synced by: LinkCode
# Date: 12/15/2026, 11:34:42 PM
# ======================================


from typing import Optional

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        return prev